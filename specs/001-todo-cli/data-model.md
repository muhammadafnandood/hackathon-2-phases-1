# Data Model: Todo CLI Application

## TodoItem Entity

### Attributes
- **id**: integer
  - Auto-incremented
  - Unique per application run
  - Required field

- **title**: string
  - Required field
  - Cannot be empty or contain only whitespace
  - Minimum length: 1 character

- **description**: string
  - Optional field
  - Defaults to empty string if not provided
  - Maximum length: 1000 characters (to prevent extremely long inputs)

- **completed**: boolean
  - Default value: false
  - Indicates whether the task is completed or pending

### Validation Rules
- Title must be provided and not empty
- Title must not consist only of whitespace characters
- ID must be unique within the application session

## TodoList Entity

### Attributes
- **items**: list of TodoItem objects
  - Stores all todo items in memory
  - Maintains order of insertion

- **next_id**: integer
  - Tracks the next available ID for auto-increment
  - Starts at 1 and increments with each new item

### Operations
- **add_item(title, description)**: Creates a new TodoItem and adds it to the list
- **get_all_items()**: Returns all items in the list
- **get_item_by_id(id)**: Returns a specific item by its ID
- **update_item(id, title, description)**: Updates an existing item
- **delete_item(id)**: Removes an item from the list
- **toggle_completion(id)**: Flips the completion status of an item

### Validation Rules
- ID must exist when performing operations on a specific item
- Title must meet validation requirements when updating