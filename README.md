# GitHub Bulk Repository Deletion Manager

A simple, lightweight Python desktop application that helps GitHub users delete multiple repositories at once using an easy checkbox-based interface.

GitHub does not provide a native multi-select option for deleting repositories. This tool provides an alternative way to manage and delete multiple repositories without manually opening each repository's settings.

## Features

- **Load Repositories:** Fetch repositories from your GitHub account or organization.
- **Checkbox Selection:** Select individual repositories for deletion.
- **Select All:** Select all loaded repositories at once.
- **Clear Selection:** Quickly deselect all repositories.
- **Public & Private Repositories:** Display repository visibility.
- **Bulk Deletion:** Delete multiple selected repositories in one operation.
- **Deletion Confirmation:** Requires an additional confirmation before deletion.
- **Activity Log:** Displays successful and failed deletion operations.
- **Simple GUI:** Easy-to-use desktop interface built with Python Tkinter.

## Application Preview

Launch the application to view your repositories, select the repositories you want to delete, and manage them from a single window.

## Technology Stack

- Python 3
- Tkinter (GUI)
- GitHub CLI (`gh`)
- GitHub REST API (accessed through GitHub CLI)

## Requirements

Before running this application, make sure you have:

1. Python 3 installed.
2. GitHub CLI installed.
3. An active GitHub account.
4. Permission to delete the repositories you want to manage.

### Install Python

Download Python:

https://www.python.org/downloads/

### Install GitHub CLI

Download GitHub CLI:

https://cli.github.com/

## Installation and Setup

### Step 1: Clone the repository

```bash
git clone https://github.com/SayeeHari/Bulk-Repo-Deletion-Windows.git
```

Navigate into the project directory:

```bash
cd github-bulk-repository-manager
```

### Step 2: Authenticate with GitHub

Open your terminal or PowerShell:

```bash
gh auth login
```

Follow the instructions to authenticate your GitHub account.

### Step 3: Enable repository deletion permission

Run:

```bash
gh auth refresh -s delete_repo
```

Authorize the requested permission when prompted.

This permission is required because deleting repositories requires additional authorization.

### Step 4: Run the application

```bash
python github_bulk_repo_manager.py
```

The desktop application will open.

## How to Use

1. Enter your GitHub username or organization name.
2. Click **Load repositories**.
3. Wait for your repositories to appear.
4. Select the repositories you want to delete using the checkboxes.
5. Use **Select All** or **Clear Selection** if required.
6. Click **DELETE SELECTED REPOSITORIES**.
7. Review the selected repository names carefully.
8. Confirm the deletion.
9. Type `DELETE` in the final confirmation prompt.

The application will process the selected repositories and display the results in the Activity section.

## ⚠️ IMPORTANT SECURITY & DELETION WARNING

**USE THIS APPLICATION AT YOUR OWN RISK.**

Repository deletion is a destructive operation. Once a repository is deleted, its contents, issues, pull requests, releases, settings, and other associated data may become inaccessible or be permanently lost.

GitHub may provide a limited recovery option in certain circumstances, but recovery is not guaranteed.

### PLEASE READ BEFORE USING

- Always verify the repository names before confirming deletion.
- Never use the **Select All** option unless you genuinely intend to delete every loaded repository.
- Do not select important personal, professional, client, production, or business repositories.
- Be particularly careful not to select the repository containing this application if you intend to keep it.
- The application does not automatically protect or exclude the repository from which it is running.
- Selecting the wrong repository can result in permanent data loss.
- Deleting a repository can also affect its forks.
- Make backups of important repositories before deleting them.
- Make sure you understand every step before proceeding.

**The final confirmation is your responsibility. The developer is not responsible for accidental repository deletion, data loss, or other consequences resulting from using this application.**

### A note about Select All

The Select All feature selects every repository currently displayed in the application.

It does not distinguish between:
- Important and unimportant repositories.
- Active and inactive projects.
- Personal and professional projects.
- The application repository and other repositories.

Always review your selection manually.

## Permissions and Privacy

This application uses GitHub CLI for authentication and repository operations.

- It does not ask you to enter your GitHub password into the application.
- It does not require you to paste a personal access token into the source code.
- Authentication is handled by GitHub CLI.
- Repository deletion requires the `delete_repo` authorization scope.

Only grant the permissions required to perform the operations you intend to use.

## Troubleshooting

**1. GitHub CLI not found**

Install GitHub CLI:

https://cli.github.com/

Restart your terminal after installation.

**2. Authentication failed**

Run:

```bash
gh auth login
```

**3. Insufficient permissions**

Run:

```bash
gh auth refresh -s delete_repo
```

**4. Repository deletion failed**

Check:
- Whether you have permission to delete the repository.
- Whether GitHub CLI is authenticated with the correct account.
- Whether the repository name is correct.
- Whether the required authorization scope has been granted.


**Disclaimer:** This is an independent community project and is not affiliated with, endorsed by, or officially supported by GitHub.

If this project helps you, consider giving it a ⭐ on GitHub!
