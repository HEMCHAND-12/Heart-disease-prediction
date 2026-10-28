# HEART clean_v2 protocol

`clean_v2` reuses the immutable `clean_v1` rule JSON and the same group-safe raw split. It is a clean rerun after clean_v1's interrupted launcher produced duplicate submissions. A durable attempt marker is appended before validation fitting; a marker blocks all retries. All model fits use the existing 600-second hard timeout.
