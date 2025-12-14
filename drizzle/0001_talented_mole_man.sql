CREATE TABLE `agents` (
	`id` int AUTO_INCREMENT NOT NULL,
	`agentName` varchar(64) NOT NULL,
	`agentType` varchar(64) NOT NULL,
	`status` enum('online','offline','error') NOT NULL DEFAULT 'offline',
	`lastHeartbeat` timestamp,
	`port` int,
	`metadata` text,
	`createdAt` timestamp NOT NULL DEFAULT (now()),
	`updatedAt` timestamp NOT NULL DEFAULT (now()) ON UPDATE CURRENT_TIMESTAMP,
	CONSTRAINT `agents_id` PRIMARY KEY(`id`),
	CONSTRAINT `agents_agentName_unique` UNIQUE(`agentName`)
);
--> statement-breakpoint
CREATE TABLE `harmonicStates` (
	`id` int AUTO_INCREMENT NOT NULL,
	`taskId` varchar(64) NOT NULL,
	`agentType` varchar(64) NOT NULL,
	`nFast` double,
	`nMedium` double,
	`nSlow` double,
	`kFundamental` double,
	`resonanceScore` double,
	`recursionDepth` int,
	`currentState` double,
	`isStable` boolean,
	`createdAt` timestamp NOT NULL DEFAULT (now()),
	CONSTRAINT `harmonicStates_id` PRIMARY KEY(`id`)
);
--> statement-breakpoint
CREATE TABLE `tasks` (
	`id` int AUTO_INCREMENT NOT NULL,
	`taskId` varchar(64) NOT NULL,
	`userId` int,
	`taskType` varchar(64) NOT NULL,
	`description` text NOT NULL,
	`status` enum('pending','processing','success','error') NOT NULL DEFAULT 'pending',
	`finalStateValue` double,
	`message` text,
	`outputData` text,
	`createdAt` timestamp NOT NULL DEFAULT (now()),
	`updatedAt` timestamp NOT NULL DEFAULT (now()) ON UPDATE CURRENT_TIMESTAMP,
	CONSTRAINT `tasks_id` PRIMARY KEY(`id`),
	CONSTRAINT `tasks_taskId_unique` UNIQUE(`taskId`)
);
--> statement-breakpoint
ALTER TABLE `tasks` ADD CONSTRAINT `tasks_userId_users_id_fk` FOREIGN KEY (`userId`) REFERENCES `users`(`id`) ON DELETE no action ON UPDATE no action;