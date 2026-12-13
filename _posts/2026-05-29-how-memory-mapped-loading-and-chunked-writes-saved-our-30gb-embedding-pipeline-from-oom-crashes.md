---
layout: post
title: "How Memory-Mapped Loading and Chunked Writes Saved Our 30GB Embedding Pipeline from OOM Crashes"
date: 2026-05-29
categories: data-engineering
tags: []
series: \"Data Pipelines"
canonical_url: "https://medium.com/@think-data/how-memory-mapped-loading-and-chunked-writes-saved-our-30gb-embedding-pipeline-from-oom-crashes-3cfcba365ebd"
original_url: "https://medium.com/@think-data/how-memory-mapped-loading-and-chunked-writes-saved-our-30gb-embedding-pipeline-from-oom-crashes-3cfcba365ebd"
---

### How Memory-Mapped Loading and Chunked Writes Saved Our 30GB Embedding Pipeline from OOM Crashes

### The Problem

We run a recommendation system that generates 256-dimensional embeddings for \~16 million healthcare members. The ML model outputs a single `.npy` file — about 30GB of float64 data (16 M rows x 257 columns). Our pipeline needed to convert this NumPy file into Parquet and load it into BigQuery for downstream serving.

Simple enough, right? Our first implementation looked like this:

```
def convert_npy_to_parquet(self):
    # Download from GCS
    bucket.blob(blob_path).download_to_filename(local_npy)
    
    # Load entire array into memory
    data = np.load(local_npy)
    
    # Build PyArrow table from all 13M rows at once
    cols = {"idx": pa.array(data[:, 0].astype(np.int64))}
    for i in range(256):
        cols[f"embedding_{i}"] = pa.array(data[:, i + 1])
    
    table = pa.table(cols)
    pq.write_table(table, local_parquet)
    
    # Upload single parquet file to GCS
    bucket.blob(parquet_blob).upload_from_filename(local_parquet)
```
It worked perfectly for our provider entity — a modest 2.8GB file with 1.4M rows. But when it hit the member entity — 30GB, 16.1M rows — the Dataproc driver process got killed with **SIGTERM (exit code 143)**.

### Understanding the Memory Arithmetic

Our Dataproc cluster used `n1-standard-16` nodes — 60GB RAM total, but after the JVM, Spark executors, YARN, and OS overhead, the driver had roughly 40GB of usable memory.

Here’s how `np.load()` + PyArrow blew past that:

The OS saw the process exceeding available memory and sent SIGTERM. Our provider data (2.8GB → \~5.6GB peak) slipped under the wire. Member data never had a chance.

### The Fix: Two Techniques, One Principle

The fix applies a single principle: **never hold the full dataset in RAM**. We used two complementary techniques.

### 1. Memory-Mapped File Access

`data = np.load(local_npy, mmap_mode='r')`
With `mmap_mode='r'`, NumPy doesn't read the file into RAM. Instead, it creates a virtual mapping — the OS pages data in from disk only when accessed and can evict pages under memory pressure. The `data` variable looks and slices like a normal array, but RAM usage stays near zero until you actually read specific rows.

**Key insight:** Memory mapping works because we access the data sequentially in chunks. The OS prefetches pages we’re about to need and can reclaim pages from chunks we’ve already processed.

### 2. Chunked Processing with Bounded Memory

Instead of converting all 16M rows at once, we process 500K rows per iteration:

```
def convert_npy_to_parquet(self, chunk_size=500_000):
    data = np.load(local_npy, mmap_mode='r')
    total_rows = data.shape[0]
    num_chunks = (total_rows + chunk_size - 1) // chunk_size
    for chunk_idx in range(num_chunks):
        start = chunk_idx * chunk_size
        end = min(start + chunk_size, total_rows)
        # Materialize only this chunk into RAM
        chunk = np.array(data[start:end])
        # Build Arrow columns from the chunk
        cols = {}
        for i, name in enumerate(id_names):
            cols[name] = pa.array(chunk[:, i].astype(np.int64))
        for i in range(num_embeddings):
            cols[f"embedding_{i}"] = pa.array(
                chunk[:, emb_start + i].astype(np.float32)
            )
        # Write and upload one parquet file per chunk
        table = pa.table(cols)
        local_parquet = f"/tmp/embeddings_chunk_{chunk_idx}.parquet"
        pq.write_table(table, local_parquet)
        bucket.blob(parquet_blob).upload_from_filename(local_parquet)
        # Free memory before next iteration
        del chunk, cols, table
        os.remove(local_parquet)
```
**The memory profile per chunk at 500K rows:**

That’s 2GB peak vs 54GB before — a **27x reduction**. It fits comfortably on any standard Dataproc node without needing a cluster upgrade.

### Why This Works with Downstream Spark

A natural concern: won’t splitting into 27 parquet files break the downstream BigQuery load?

No — because Spark’s `read.parquet()` already handles multi-file directories natively:

`df = self.spark.read.parquet(f"{input_path}/*.parquet")`
Spark treats a directory of parquet files as a single dataset. In fact, this is better for parallelism — Spark can assign different chunk files to different executors for concurrent reading, instead of having one executor handle a single monolithic file.

### The Float32 Optimization (Bonus)

While fixing the OOM, we also cast embeddings from float64 to float32:

`cols[f"embedding_{i}"] = pa.array(chunk[:, emb_start + i].astype(np.float32))`
For ML embeddings, float32 (7 significant digits) is more than sufficient — most embedding models produce float32 natively. The float64 precision was just NumPy’s default, not extra meaningful information.

This halved the parquet file size on GCS (\~13.5GB instead of \~27GB) and further reduced per-chunk memory usage.

*Note: BigQuery auto-promotes float32 to FLOAT64 on ingestion, so the warehouse schema stays unchanged. The savings are in storage and transfer, not in BQ.*

### Choosing the Chunk Size

The 500K row chunk size wasn’t arbitrary. Here’s the trade-off:

500K hits the sweet spot: low enough memory that it runs safely on standard nodes with room to spare, few enough chunks that GCS upload overhead is negligible (each upload is \~500MB and takes seconds on internal GCP networking).

### What We Didn’t Do

A few alternatives we considered and rejected:

**Upgrading to n1-highmem-16 (104GB RAM):** This would've worked, but it's treating the symptom — the next time the embedding dimension or member count grows, we'd hit the wall again. Chunked processing scales indefinitely without cluster changes.

**Using PySpark for the conversion:** Spark can read parquet natively, but it can’t read `.npy` files. We'd need to write a custom InputFormat or preprocess with Python anyway. Keeping it in Python with PyArrow is simpler and the conversion is a driver-only task.

**Streaming the npy from GCS without downloading:** NumPy’s `.npy` format requires seeking to read the header and data, which doesn't play well with streaming. The download is a fixed one-time cost and enables memory mapping.

### Results

### Key Takeaways

1. **np.load()**
 **without** **mmap_mode**
 **loads the entire file into RAM.** For files under a few GB, this is fine. For large files, always use `mmap_mode='r'`.
2. **PyArrow table construction allocates new memory for every column.** Even if your source array is memory-mapped, the moment you call `pa.array()` on the full column, you've materialized it.
3. **Chunk processing is the standard pattern for bounded-memory ETL.** It’s not just for distributed systems — even single-node Python benefits from processing data in passes.
4. **Multiple parquet files are a feature, not a bug.** Every modern analytics engine (Spark, BigQuery, DuckDB) is optimized for reading partitioned parquet directories. A single monolithic file is often worse for parallelism.
5. **Profile memory arithmetically before running.** If your pipeline processes N bytes of input and you can calculate that peak memory will be 2N or 3N, you can predict OOM failures before they happen in production.

*This fix was part of an ML embedding pipeline that converts SmartRec neural embeddings into BigQuery feature tables for real-time recommendation serving.*

---

*Originally published on [Medium](https://medium.com/@think-data/how-memory-mapped-loading-and-chunked-writes-saved-our-30gb-embedding-pipeline-from-oom-crashes-3cfcba365ebd).*
