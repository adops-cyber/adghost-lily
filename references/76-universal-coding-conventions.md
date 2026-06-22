<!-- Imported and integrated from uploaded v2.0 file: CONVENTIONS.md. Use as scoped reference, not always-loaded context. -->

# 📋 Universal Coding Conventions v2.0

<tldr>Code is read 10x more than it's written.</tldr>

## Philosophy

**Code is read 10x more than it's written. Write for humans first, machines second.**

## Naming Conventions

### Files
```
Components:     PascalCase.tsx          (UserProfile.tsx)
Hooks:          useCamelCase.ts         (useAuth.ts)
Utilities:      camelCase.ts            (formatDate.ts)
Constants:      UPPER_SNAKE_CASE.ts     (API_ENDPOINTS.ts)
Types:          PascalCase.ts           (UserTypes.ts)
Tests:          *.test.ts or *.spec.ts  (UserProfile.test.tsx)
Styles:         kebab-case.module.css   (user-profile.module.css)
Config:         kebab-case.config.ts    (tailwind.config.ts)
```

### Variables & Functions
```typescript
// Constants
const MAX_RETRY_COUNT = 3;
const API_BASE_URL = 'https://api.example.com';

// Variables
const userProfile = ...;
const isLoading = ...;
const hasError = ...;

// Functions
function getUserById(id: string): User { ... }
function handleSubmit(event: FormEvent): void { ... }
function isValidEmail(email: string): boolean { ... }

// Async functions
async function fetchUserData(id: string): Promise<User> { ... }

// Boolean getters
function isUserAdmin(user: User): boolean { ... }
function hasPermission(user: User, permission: string): boolean { ... }

// Event handlers
function onClickHandler() { ... }
function onSubmitHandler() { ... }
```

### React Components
```typescript
// Component names: PascalCase
function UserProfile({ userId }: UserProfileProps) { ... }

// Props interface: ComponentName + Props
interface UserProfileProps {
  userId: string;
  onUpdate?: (user: User) => void;
}

// Hooks: use + descriptive name
function useUser(userId: string) { ... }

// Context: descriptive + Context
const AuthContext = createContext<AuthContextType | null>(null);
```

### Database
```sql
-- Tables: plural, snake_case
CREATE TABLE users (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  email VARCHAR(255) NOT NULL UNIQUE,
  created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
  updated_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);

-- Columns: snake_case
-- Foreign keys: table_name_id
-- Junction tables: table1_table2
```

### API Endpoints
```
GET    /api/v1/users           # List users
GET    /api/v1/users/:id       # Get user
POST   /api/v1/users           # Create user
PUT    /api/v1/users/:id       # Update user (full)
PATCH  /api/v1/users/:id       # Update user (partial)
DELETE /api/v1/users/:id       # Delete user

# Nested resources
GET    /api/v1/users/:id/posts # Get user's posts
POST   /api/v1/users/:id/posts # Create post for user
```

## Code Structure

### File Organization
```typescript
// 1. Imports (external first, then internal)
import React from 'react';
import { useQuery } from '@tanstack/react-query';
import { useAuth } from '@/hooks/useAuth';
import { UserCard } from '@/components/UserCard';
import { formatDate } from '@/utils/formatDate';

// 2. Types/Interfaces
interface UserProfileProps {
  userId: string;
}

// 3. Constants
const REFETCH_INTERVAL = 30000;

// 4. Component/Function
export function UserProfile({ userId }: UserProfileProps) {
  // 4a. Hooks
  const { user } = useAuth();
  const { data, isLoading } = useQuery({ ... });

  // 4b. Derived state
  const isOwner = user?.id === userId;

  // 4c. Handlers
  const handleUpdate = useCallback(() => { ... }, []);

  // 4d. Effects
  useEffect(() => { ... }, []);

  // 4e. Render
  if (isLoading) return <Loading />;
  if (!data) return <NotFound />;

  return (
    <div>
      <UserCard user={data} isOwner={isOwner} />
      <button onClick={handleUpdate}>Update</button>
    </div>
  );
}

// 5. Default export (if needed)
export default UserProfile;
```

### Function Structure
```typescript
// Small, single-purpose functions
// Max 50 lines per function
// Max 3 parameters (use object for more)

// ❌ BAD: Too many parameters
function createUser(name, email, password, role, avatar, bio, phone) { ... }

// ✅ GOOD: Object parameter
function createUser(params: CreateUserParams) { ... }

interface CreateUserParams {
  name: string;
  email: string;
  password: string;
  role?: UserRole;
  avatar?: string;
  bio?: string;
  phone?: string;
}
```

## Error Handling

### Frontend
```typescript
// Always handle errors
try {
  const data = await fetchUser(id);
  setUser(data);
} catch (error) {
  // Log for debugging
  console.error('Failed to fetch user:', error);

  // Show user-friendly message
  toast.error('Unable to load user profile. Please try again.');

  // Set error state
  setError(error instanceof Error ? error.message : 'Unknown error');
}
```

### Backend
```typescript
// Standardized error responses
{
  "error": {
    "code": "USER_NOT_FOUND",
    "message": "User with ID '123' not found",
    "details": { "userId": "123" },
    "timestamp": "2026-06-12T16:50:00Z",
    "requestId": "req-abc123"
  }
}

// Error codes
const ErrorCodes = {
  VALIDATION_ERROR: 'VALIDATION_ERROR',
  AUTHENTICATION_ERROR: 'AUTHENTICATION_ERROR',
  AUTHORIZATION_ERROR: 'AUTHORIZATION_ERROR',
  NOT_FOUND: 'NOT_FOUND',
  CONFLICT: 'CONFLICT',
  RATE_LIMITED: 'RATE_LIMITED',
  INTERNAL_ERROR: 'INTERNAL_ERROR'
} as const;
```

### Never Swallow Errors
```typescript
// ❌ BAD: Swallowing error
try {
  await riskyOperation();
} catch (e) {
  // Error silently swallowed!
}

// ✅ GOOD: Log and handle
try {
  await riskyOperation();
} catch (error) {
  logger.error('Risky operation failed', { error, context: 'user-service' });
  throw new AppError('Operation failed', ErrorCodes.INTERNAL_ERROR);
}
```

## TypeScript Rules

### Strict Mode
```json
{
  "compilerOptions": {
    "strict": true,
    "noImplicitAny": true,
    "strictNullChecks": true,
    "strictFunctionTypes": true,
    "noUnusedLocals": true,
    "noUnusedParameters": true,
    "noImplicitReturns": true,
    "noFallthroughCasesInSwitch": true
  }
}
```

### No `any`
```typescript
// ❌ BAD
function processData(data: any) { ... }

// ✅ GOOD
function processData(data: UserData) { ... }

// ✅ GOOD: Unknown with type guard
function processData(data: unknown) {
  if (isUserData(data)) {
    // Now data is UserData
  }
}
```

### Use Type Inference Wisely
```typescript
// ✅ GOOD: Inference works
const users: User[] = await fetchUsers();
const count = users.length; // number (inferred)

// ✅ GOOD: Explicit when unclear
const result: Result<User, Error> = await fetchUser(id);

// ❌ BAD: Over-specifying
const name: string = 'John'; // Type is obvious
```

## Comments

### When to Comment
```typescript
// ✅ GOOD: Why, not what
// Using debounce to prevent excessive API calls during typing
const debouncedSearch = useDebounce(searchQuery, 300);

// ✅ GOOD: Complex logic explanation
// We need to merge local and remote state carefully
// to avoid overwriting optimistic updates
const mergedState = mergeStates(localState, remoteState);

// ❌ BAD: What is obvious
// Increment counter
setCounter(counter + 1);

// ❌ BAD: Outdated comment
// TODO: Fix this (already fixed)
```

### JSDoc for Public APIs
```typescript
/**
 * Fetches a user by their unique identifier.
 *
 * @param userId - The unique identifier of the user
 * @returns The user object if found
 * @throws {NotFoundError} If user does not exist
 * @throws {AuthError} If not authenticated
 *
 * @example
 * const user = await getUserById('user-123');
 * console.log(user.name);
 */
export async function getUserById(userId: string): Promise<User> { ... }
```

## Testing Conventions

### Test Structure
```typescript
describe('UserProfile', () => {
  // Arrange
  const mockUser = { id: '1', name: 'John' };

  describe('when user is loaded', () => {
    it('should display user name', () => {
      // Arrange
      render(<UserProfile userId="1" />);

      // Act
      const nameElement = screen.getByText('John');

      // Assert
      expect(nameElement).toBeInTheDocument();
    });
  });

  describe('when user is not found', () => {
    it('should display not found message', () => {
      render(<UserProfile userId="999" />);
      expect(screen.getByText('User not found')).toBeInTheDocument();
    });
  });
});
```

### Test Naming
```
should [expected behavior] when [condition]
should display user name when user is loaded
should show error when API fails
should disable button when form is invalid
```

## Accessibility (a11y)

### Required Patterns
```tsx
// Images MUST have alt text
<img src="avatar.jpg" alt="John's profile picture" />

// Buttons MUST be keyboard accessible
<button onClick={handleClick}>Submit</button>

// Forms MUST have labels
<label htmlFor="email">Email</label>
<input id="email" type="email" aria-required="true" />

// Error messages MUST be associated
<input aria-describedby="email-error" aria-invalid={hasError} />
<span id="email-error" role="alert">{error}</span>

// Focus management
<button ref={focusRef} autoFocus>First action</button>

// Skip links
<a href="#main-content" className="sr-only">Skip to main content</a>
<main id="main-content">...</main>
```

## Import Order
```typescript
// 1. React/Next (if using)
import React from 'react';

// 2. External libraries
import { useQuery } from '@tanstack/react-query';
import { z } from 'zod';

// 3. Internal absolute imports
import { Button } from '@/components/ui/Button';
import { useAuth } from '@/hooks/useAuth';

// 4. Internal relative imports
import { UserCard } from './UserCard';
import styles from './UserProfile.module.css';

// 5. Types
import type { User } from '@/types/user';
```

## Git Conventions

### Commit Messages
```
type(scope): description

feat(auth): add OAuth2 login
fix(api): handle null user in middleware
docs(readme): update installation steps
test(user): add edge case tests
refactor(utils): simplify date formatting
perf(db): add index on user.email
security(auth): rotate JWT secret
```

### Commit Types
- `feat`: New feature
- `fix`: Bug fix
- `docs`: Documentation
- `style`: Formatting (no code change)
- `refactor`: Code restructuring
- `perf`: Performance improvement
- `test`: Tests
- `chore`: Maintenance
- `security`: Security fix

## Documentation

### README Requirements
Every project MUST have:
```
1. Project name and description
2. Tech stack
3. Installation steps
4. Environment variables (from .env.example)
5. Running locally
6. Running tests
7. Deployment instructions
8. Contributing guidelines
9. License
```

### Code Documentation
```typescript
// Complex functions need inline comments
// Business logic needs explanation
// API endpoints need OpenAPI spec
// Database changes need migration notes
```
