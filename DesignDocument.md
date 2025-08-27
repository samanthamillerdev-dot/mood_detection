# Mood Detection and Audio Storage/Retrieval System - Design Document

## Introduction

The Mood Detection and Audio Storage/Retrieval System is a cloud-based solution that allows users to store and retrieve audio files based on mood. It leverages cloud services to handle audio storage and metadata management.

## Architecture Diagram

![Architecture Diagram](architect_diagram.png)

The architecture diagram illustrates the components and their interactions within the system.

## Cloud Components

### Azure Blob Storage

Azure Blob Storage is used for storing audio files in the cloud. It provides a scalable and durable solution for managing audio assets.

- **Blob Containers**: Audio files are organized within Azure Blob containers, where each container represents a collection of audio files.

### PostgreSQL Database

A PostgreSQL database is used to store metadata related to the audio files. It manages information such as filenames, upload timestamps, and Blob Storage URLs.

- **Tables**: The database contains a single table called `audio_metadata` to store the metadata.

## System Workflow

### Audio Storage Workflow

1. The user initiates the "store" action by providing the path to an audio file via the command-line interface (CLI).
2. The CLI invokes the `store_audio` method of the `MoodDetection` class.
3. The system checks the audio file format and duration.
4. If the audio file is valid, it is uploaded to Azure Blob Storage, and a URL is generated.
5. Metadata about the audio file is recorded in the PostgreSQL database.
6. The user receives a confirmation that the audio file has been stored successfully.

### Audio Retrieval Workflow

1. The user initiates the "retrieve" action via the CLI.
2. The `determine_mood_by_time` method in the `MoodDetection` class determines the current mood based on the time of day.
3. The system queries the PostgreSQL database for the most recent audio file associated with the determined mood.
4. If a suitable audio file is found, its URL is retrieved from Azure Blob Storage.
5. The system returns the audio file's URL to the user.

## Security Considerations

- **Azure Blob Storage**: Access to the Blob Storage is controlled using the Azure connection string and Shared Access Signatures (SAS tokens). Only authorized users and the system have access to the Blob Storage.

- **PostgreSQL Database**: The PostgreSQL database is protected with strong access controls. User roles and passwords are configured securely.

## Scalability and Performance

The system's performance and scalability are primarily reliant on the underlying cloud services:

- **Azure Blob Storage**: Azure Blob Storage can scale horizontally to accommodate growing numbers of audio files. It is designed for high availability and durability.

- **PostgreSQL Database**: PostgreSQL can be scaled by optimizing database queries and, if needed, by using managed database services in the cloud.

## Deployment

To deploy the system, follow the installation and configuration instructions provided in the [README.md](README.md) file. Ensure that you have the necessary Azure Blob Storage and PostgreSQL configurations in place.

## Conclusion

The Mood Detection and Audio Storage/Retrieval System offers a scalable and efficient solution for storing and retrieving audio files based on mood. Leveraging cloud components such as Azure Blob Storage and PostgreSQL, it ensures robust audio file management and metadata storage. The provided architecture diagram gives a visual representation of the system's components and their interactions.
