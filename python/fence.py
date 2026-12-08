def can_issue(tag,older_fences,older_memory):
    """Full barrier abstraction, not complete RVWMO."""
    return not any(f<tag for f in older_fences)
def can_retire_fence(tag,older_memory,store_buffer_empty):
    return store_buffer_empty and not any(m<tag for m in older_memory)
