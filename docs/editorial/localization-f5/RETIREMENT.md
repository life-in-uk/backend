# Retire a superseded READY Guide batch

Retirement is an explicit owner decision about an unpublished draft. `RETIRED` is terminal. `EXPIRED` continues to describe a validity deadline and `SUPERSEDED` describes a previously published batch replaced by a newer publication.

Use this procedure only after the backend change is deployed and the owner authorizes the exact pending batch IDs. Use the existing private loopback owner session in the `APPROVAL` role.

1. Take and verify the usual off-instance backup. Confirm the expected READY batch IDs, source revision IDs, five reviewed hashes per batch and all live predecessor pins. Verify that the corrected release has separate content hashes.
2. Retrieve `GET /api/owner/editorial/batches/{batchId}`. Match the batch ID, source revision, five locale revisions and review hashes to the approved retirement scope. Save the returned `reviewDigest`.
3. Send `POST /api/owner/editorial/batches/{batchId}/retire` with the existing approval session cookie and `X-CSRF-Token`. Use the exact digest and the approved reason.

   ```json
   {
     "expectReviewDigest": "<reviewDigest from the matching batch detail>",
     "reason": "Superseded by the owner-accepted corrected F5 replacement."
   }
   ```

4. Save the receipt. It records the actor, UTC timestamp, reason, terminal status, batch and source revision IDs, source digest, parent revision and five original locale revision IDs and review hashes. The status and receipt commit together. The original draft and reviews remain accessible through the batch detail. An identical retry under the same owner identity returns the original receipt. A changed digest, reason or actor returns HTTP 409. Stop on any unexpected result and reconcile receipts before continuing.
5. Verify that only the selected pending batches were retired and all original review records, public bodies, publication history and predecessor pins match the before snapshot. Public content and catalogue counts stay the same throughout retirement.

For F5, retire only the nine approved old batches. Keep the corrected manifest and all 50 live pins, including the urgent dental guard, unchanged. Once the corrected release specification is on main with CI and its protected production run is separately authorized, use the existing unified workflow. Preflight checks the predecessors again. The workflow backs up, stages the corrected drafts, records fresh review evidence and publishes through the protected path.

The operation needs no SSM, IAM or workflow changes. Keep a backend version that understands retirement installed after using the operation, since earlier code lacks the retired-source publication guard. Retirement does not need a public-content rollback.
