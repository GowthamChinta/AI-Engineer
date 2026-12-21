# Idea 2: Internal complaint to production-ready merge request

Captured: 2026-12-20

## Summary
A LangChain pipeline that takes an internal-organization complaint from a user, performs a list of operations (fixed or definitive) to resolve it, writes code where possible, and delivers a merge request (MR) for rollout to production.

## Flow
1. **Intake:** the user submits an issue or complaint.
2. **Operations:** the pipeline runs a list of definitive operations that perform the tasks.
3. **Code:** where the fix needs code, the pipeline writes it.
4. **Deliver:** the pipeline opens an MR for rollout to production.

## Open items
- Which operations are in the definitive list.
- Which intake channel complaints arrive through.
