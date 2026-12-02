-- Retirement is an owner decision about a reviewed draft. Expiry is validity-based.
ALTER TABLE guide_content_batch
    DROP CONSTRAINT guide_content_batch_status_check,
    ADD CONSTRAINT guide_content_batch_status_check
        CHECK (status IN ('DRAFT', 'READY', 'APPROVED', 'PUBLISHED', 'EXPIRED', 'SUPERSEDED', 'RETIRED')),
    ADD COLUMN retirement jsonb,
    ADD CONSTRAINT guide_content_batch_retirement_check
        CHECK ((status = 'RETIRED') = (retirement IS NOT NULL)
            AND (status <> 'RETIRED' OR (approved_at IS NULL AND published_at IS NULL
                AND jsonb_typeof(retirement) = 'object')));
