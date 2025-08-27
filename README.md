# Mood Detection and Audio Storage/Retrieval System

This project is a Python-based system that allows you to store and retrieve audio files based on mood. It uses a combination of PostgreSQL for storing metadata, Azure Blob Storage for storing audio files, and audio processing with Pydub. Additionally, the system can determine the mood of the current time of day and retrieve audio files corresponding to that mood.

## Table of Contents

- [Getting Started](#getting-started)
- [Prerequisites](#prerequisites)
- [Installation](#installation)
- [Usage](#usage)
- [Configuration](#configuration)
- [Dependencies](#dependencies)

## Getting Started

To get started with this system, follow the instructions below.

## Prerequisites

Before using this system, you need to have the following prerequisites:

- Python 3.6 or higher
- PostgreSQL database (with required privileges)
- Azure Blob Storage account

## Installation

1. Install the required dependencies:

   ```shell
   pip install -r requirements.txt
   ```

## Usage

The system provides three main actions: store, retrieve, and create_database. You can execute these actions by running the cli.py script from the command line.

```shell
python cli.py [action] [file_path]
```

- `[action]` can be one of the following: store, retrieve, or create_database.
- `[file_path]` is optional and should be provided when performing the store action. It should point to an audio file in .wav or .mp3 format.
  Example usage:

Create the PostgreSQL database:

```shell
python cli.py create_database
```

Store an audio file:

```shell
python cli.py store path/to/your/audiofile.wav
```

Retrieve audio based on the current mood:

```shell
python cli.py retrieve
```

## Configuration

The system's configuration is managed in the config.py file. Update the following configuration variables with your specific details:

- AZURE_CONNECTION_STRING: Your Azure Blob Storage connection string.
- CONTAINER_NAME: The name of the Azure Blob Storage container.
- PostgreSQL configuration including host, port, database name, user, and password.

## Dependencies

This project relies on several Python libraries, which are listed in the requirements.txt file. You can install these dependencies using pip as described in the installation section.
