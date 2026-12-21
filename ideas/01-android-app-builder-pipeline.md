# Idea 1: Chatbot that builds, tests and improves Android apps

Captured: 2026-12-20

## Summary
A LangChain chatbot where a user gives a brief description of an Android app. A pipeline of models builds it, tests it, improves it from global customer feedback, and releases it to the app store.

## Flow
1. **Intake:** the chatbot takes a brief app description from the user.
2. **Build:** an efficient model builds the Android application.
3. **Test:** the build goes to testing.
   - Failure: send back to Build, then test again.
   - Success: go to Improve.
4. **Improve:** an efficiency AI model reads customer reviews and feedback from across the globe to learn what customers want, and checks whether that can go into the existing app.
   - Improvement possible: go back to Build and apply it.
   - No improvement possible: release to the app store.

## Loops
- Build <-> Test until tests pass.
- Build -> Test -> Improve -> Build until no more improvements are possible.

## Open items
- Model choice per stage.
- Where the review and feedback data comes from.
