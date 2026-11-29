# Activity 2: Debugging Common Programming and Workflow Errors

## 1. Introduction
Debugging is the process of identifying, analysing and fixing errors in a program or development workflow.

## 2. Common Git Errors

| Error Message | Cause | Solution |
|---|---|---|
| Fatal: not a git repository | Wrong project directory | Open the correct repository |
| Error: failed to push | Remote repository has newer changes | Pull changes before pushing |
| Permission denied | Authentication problem | Check GitHub permissions |
| Your branch is behind | Remote branch has newer commits | Pull the latest changes |
| Nothing to commit | No new changes detected | Check git status |
| Merge conflict | Different changes in the same file | Resolve conflicting lines |

## 3. Merge Conflict Demonstration

A merge conflict occurs when two branches modify the same part of a file.

### Steps performed:
1. Created a feature branch.
2. Modified the same Python file in two branches.
3. Merged the branches.
4. Identified conflict markers.
5. Resolved the conflict manually.
6. Successfully committed the resolved file.

## 4. Debugging API Errors

| HTTP Error | Meaning | Solution |
|---|---|---|
| 400 | Bad Request | Check request parameters |
| 401 | Unauthorized | Check authentication |
| 403 | Forbidden | Check access permissions |
| 404 | Not Found | Check API URL |
| 500 | Internal Server Error | Check server-side issues |

## 5. Useful Git Commands

```bash
git status
git log --oneline
git diff
git remote -v
git branch
git checkout main
git pull
git push
```

## 6. Conclusion

This activity helped me understand common programming errors, Git workflow problems, merge conflicts and their solutions. I also learned how to debug API errors and use Git commands effectively.