//! MemoryBackend trait for all storage backends.

use personaljarvis_core::{PersonalJarvisError, RetrievalResult};
use serde_json::Value;

pub trait MemoryBackend: Send + Sync {
    fn backend_id(&self) -> &str;
    fn store(
        &self,
        content: &str,
        source: &str,
        metadata: Option<&Value>,
    ) -> Result<String, PersonalJarvisError>;
    fn retrieve(
        &self,
        query: &str,
        top_k: usize,
    ) -> Result<Vec<RetrievalResult>, PersonalJarvisError>;
    fn delete(&self, doc_id: &str) -> Result<bool, PersonalJarvisError>;
    fn clear(&self) -> Result<(), PersonalJarvisError>;
    fn count(&self) -> Result<usize, PersonalJarvisError>;
}
