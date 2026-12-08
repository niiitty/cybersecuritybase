PRAGMA foreign_keys=OFF;
BEGIN TRANSACTION;
CREATE TABLE IF NOT EXISTS "users" ("username" text NOT NULL, "password" text NOT NULL);
CREATE TABLE IF NOT EXISTS "tasks" ("task" text NOT NULL, "user_id" int NOT NULL);
COMMIT;