This is the project name is "Book Library management System"

Credentials for login: (You also can create more users in admin panel.)
1. SuperAdmin:
    Username: superadmin
    Password: Okay@123

2. Admin:
    Username: admin1
    Password: Okay@123

3. User:
    Username: user1
    Password: Okay@123

You can run this project:
    1. create the virtual environment
    2. install dependencies using requirements.txt file by "pip install -r requirements.txt" command.
    3. then you can run "python manage.py runserver"

Completed and Implemented:

    The Roles and their Permissions:

        - Super Admin: Has full access to all operations (CRUD) across the system.
        - Admin: Can add, view and edit book details, but cannot delete books.
        - User: Can only view book details.

 
    Admin Page for Scraping:

        - Integrate a dropdown menu listing book categories (e.g., Travel, Classics, Music, Art).  

        - Populate the dropdown with 15-20 distinct categories.  

        - Include a button labeled "Scrape" to trigger scraping actions for the selected category.  

    User Page:

        - Provide users with the ability to filter books by selecting a category from a dropdown menu.
    
    Core Features:

        - Admins can add new books with details such as title, genre, price, description, etc.

        - All users can view the list of books or search for specific books by title or genre.

        - Admins can update book details.

        - Admins can remove books from the system.

        - Use web scraping techniques to extract book details from the website http://books.toscrape.com/.

        - Extract key information such as the book's title, genre, price, and description.

        -   add the scraped book data into the library database.
    
    Requirements:

        - Build the system using Django.
        - Implement CRUD operations.
        - Store data using SQLite or PostgreSQL.
        - Write unit tests for key endpoints using pytest or unittest.
        - For Web Scraping use python libraries like BeautifulSoup, selenium.



