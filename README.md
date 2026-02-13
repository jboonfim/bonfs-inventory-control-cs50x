# BONFS Inventory Control

#### Video Demo: https://www.youtube.com/watch?v=6bQdI5kKPRc
#### Description

BONFS Inventory Control is a web-based inventory management system created to solve a real inventory control problem faced by my construction materials company, especially regarding products sold online. Before this system was developed, inventory control was handled manually using notes and spreadsheets, which often caused errors, inconsistent stock information, and difficulties in tracking product availability. The system centralizes all inventory information in one place, making it easier to manage products, monitor stock quantities, and register stock movements on a daily basis. By reducing manual processes, the application helps minimize common mistakes and provides more reliable information for operational decisions. Although the system can still be expanded with additional features, it already meets the current needs of the business and can be used effectively in a real working environment.

## The Problem

Managing inventory manually in a construction materials company is inefficient and risky, especially when dealing with online sales. Stock quantities were often inaccurate, which could result in selling products that were no longer available or failing to restock items at the appropriate time. In addition, there was no centralized system to track product entries and outputs, making it difficult to understand stock movement, maintain organization, and assess the overall inventory value. These issues highlighted the need for an automated and centralized inventory control system capable of providing accurate information, improving organization, and supporting better decision-making.

## How the System Works

After logging in, the user is redirected to the main dashboard, which provides a general overview of the inventory and displays key information such as the total number of registered products, products sold during the day, total stock value, total stock cost, and recent inventory movements. From the dashboard, the user can access the product list, where all registered products are displayed in an organized manner, and new products can be added through the product registration feature by providing details such as name, description, cost price, selling price, quantity in stock, and barcode. When a product is sold or removed from stock, the user registers the output, and the system automatically updates the available quantity while recording the movement with a timestamp. All inventory movements are stored and can later be reviewed in the reports section, ensuring transparency, traceability, and data consistency across the system.

## Project Objectives

The system was developed using HTML, CSS, and JavaScript to build the user interface and handle basic client-side interactions, while Python and the Flask framework were used on the backend to manage routing, application logic, and communication with the database. An SQLite database was used to store user data, product information, and inventory movements in a simple and reliable way. During development, artificial intelligence tools such as ChatGPT, Gemini, and Claude AI were used as auxiliary learning resources when facing specific technical doubts or implementation issues that were difficult to resolve through documentation or online forums. These tools were used as a support for understanding concepts and debugging, not for generating the final project code.

## Features

- User authentication with login and registration
- Secure access to inventory data
- Main dashboard with general inventory statistics
- Product registration with detailed information
- Automatic stock quantity updates when products are sold or removed
- Inventory movement logging with date and time
- Simple reporting system for tracking stock entries and outputs

## Technologies Used

This project was developed using the following technologies:

### Frontend
- HTML for structuring the web pages
- CSS for styling and visual layout
- JavaScript for basic interactivity and user experience improvements

### Backend
- Python as the main programming language
- Flask framework to manage routes, application logic, and server-side processing

### Database
- SQLite relational database to store users, products, inventory movements, and logs

These technologies were chosen because they align well with the topics covered in the CS50x course and are suitable for building a lightweight, functional, and efficient web application.

## Design Decisions

Some key decisions were made during development to keep the system simple, functional, and easy to maintain. The general structure and workflow were inspired by a finance-style web application, especially in how information is organized and updated dynamically on the screen. Flask was chosen as the backend framework because it allows rapid development while keeping the codebase straightforward, and SQLite was selected as the database due to its reliability and low setup complexity. On the frontend, the interface was intentionally kept clean and minimal, prioritizing clarity and usability over complex visual elements, so that users without technical experience can navigate the system and perform daily inventory tasks without difficulty.

## Challenges Faced

One of the biggest challenges during development was working with JavaScript, as I had limited prior experience with the language. Understanding how JavaScript interacts with both the frontend and backend required additional study and experimentation. Ensuring data consistency when updating stock quantities was another major challenge, especially when handling multiple inventory operations. Integrating the frontend with the backend using Flask templates also required careful planning, but it significantly improved my understanding of full-stack web development.

## File Structure and Explanation

Below is an overview of the project’s file structure and a brief explanation of the purpose of each main file and directory:

- `app.py`  
  This is the core file of the application. It initializes the Flask app and is responsible for defining all routes, handling user authentication, managing inventory logic such as product registration and stock updates, and communicating with the SQLite database. It acts as the central point connecting the frontend, backend, and database.

- `templates/`  
  This directory contains all HTML templates used to render the web pages of the system. The templates are rendered dynamically by Flask and receive data from the backend.
  - `layout.html`: Base template that defines the general page structure and layout shared across the application.
  - `login.html`: Login page where users authenticate to access the system.
  - `register.html`: User registration page for creating new accounts.
  - `dashboard.html`: Main dashboard displaying general inventory statistics and recent activity.
  - `products.html`: Displays the list of registered products and allows users to view inventory information.
  - `register_products.html`: Page used to register new products into the inventory.
  - `register_outputs.html`: Page used to register product outputs, such as sales or stock removals.
  - `report.html`: Displays reports of inventory movements, including product entries and outputs with timestamps.

- `static/`  
  This directory stores all static files used by the application.
  - `icon.ico`: Application icon used in the browser.
  - `styles.css`: Defines the visual style, layout, and overall appearance of the system.
  - `images/`:
    - `logo_imagem.png`: Logo image displayed on the system’s pages.

- `estoque.db`  
  SQLite database file that stores all persistent data used by the application, including user accounts, registered products, stock quantities, and inventory movement records.

## Future Improvements

Several improvements could be made to expand the system in the future. These include implementing user roles with different permission levels, integrating barcode scanners to speed up product registration, and synchronizing the inventory with online sales platforms. Additional reporting features, such as date filters and data export options, could further improve inventory analysis and support better decision-making. Finally, the user interface could be refined to enhance usability and improve the overall user experience.

## Conclusion

=======
# BONFS Inventory Control

#### Video Demo: https://www.youtube.com/watch?v=6bQdI5kKPRc
#### Description

BONFS Inventory Control is a web-based inventory management system created to solve a real inventory control problem faced by my construction materials company, especially regarding products sold online. Before this system was developed, inventory control was handled manually using notes and spreadsheets, which often caused errors, inconsistent stock information, and difficulties in tracking product availability. The system centralizes all inventory information in one place, making it easier to manage products, monitor stock quantities, and register stock movements on a daily basis. By reducing manual processes, the application helps minimize common mistakes and provides more reliable information for operational decisions. Although the system can still be expanded with additional features, it already meets the current needs of the business and can be used effectively in a real working environment.

## The Problem

Managing inventory manually in a construction materials company is inefficient and risky, especially when dealing with online sales. Stock quantities were often inaccurate, which could result in selling products that were no longer available or failing to restock items at the appropriate time. In addition, there was no centralized system to track product entries and outputs, making it difficult to understand stock movement, maintain organization, and assess the overall inventory value. These issues highlighted the need for an automated and centralized inventory control system capable of providing accurate information, improving organization, and supporting better decision-making.

## How the System Works

After logging in, the user is redirected to the main dashboard, which provides a general overview of the inventory and displays key information such as the total number of registered products, products sold during the day, total stock value, total stock cost, and recent inventory movements. From the dashboard, the user can access the product list, where all registered products are displayed in an organized manner, and new products can be added through the product registration feature by providing details such as name, description, cost price, selling price, quantity in stock, and barcode. When a product is sold or removed from stock, the user registers the output, and the system automatically updates the available quantity while recording the movement with a timestamp. All inventory movements are stored and can later be reviewed in the reports section, ensuring transparency, traceability, and data consistency across the system.

## Project Objectives

The system was developed using HTML, CSS, and JavaScript to build the user interface and handle basic client-side interactions, while Python and the Flask framework were used on the backend to manage routing, application logic, and communication with the database. An SQLite database was used to store user data, product information, and inventory movements in a simple and reliable way. During development, artificial intelligence tools such as ChatGPT, Gemini, and Claude AI were used as auxiliary learning resources when facing specific technical doubts or implementation issues that were difficult to resolve through documentation or online forums. These tools were used as a support for understanding concepts and debugging, not for generating the final project code.

## Features

- User authentication with login and registration
- Secure access to inventory data
- Main dashboard with general inventory statistics
- Product registration with detailed information
- Automatic stock quantity updates when products are sold or removed
- Inventory movement logging with date and time
- Simple reporting system for tracking stock entries and outputs

## Technologies Used

This project was developed using the following technologies:

### Frontend
- HTML for structuring the web pages
- CSS for styling and visual layout
- JavaScript for basic interactivity and user experience improvements

### Backend
- Python as the main programming language
- Flask framework to manage routes, application logic, and server-side processing

### Database
- SQLite relational database to store users, products, inventory movements, and logs

These technologies were chosen because they align well with the topics covered in the CS50x course and are suitable for building a lightweight, functional, and efficient web application.

## Design Decisions

Some key decisions were made during development to keep the system simple, functional, and easy to maintain. The general structure and workflow were inspired by a finance-style web application, especially in how information is organized and updated dynamically on the screen. Flask was chosen as the backend framework because it allows rapid development while keeping the codebase straightforward, and SQLite was selected as the database due to its reliability and low setup complexity. On the frontend, the interface was intentionally kept clean and minimal, prioritizing clarity and usability over complex visual elements, so that users without technical experience can navigate the system and perform daily inventory tasks without difficulty.

## Challenges Faced

One of the biggest challenges during development was working with JavaScript, as I had limited prior experience with the language. Understanding how JavaScript interacts with both the frontend and backend required additional study and experimentation. Ensuring data consistency when updating stock quantities was another major challenge, especially when handling multiple inventory operations. Integrating the frontend with the backend using Flask templates also required careful planning, but it significantly improved my understanding of full-stack web development.

## File Structure and Explanation

Below is an overview of the project’s file structure and a brief explanation of the purpose of each main file and directory:

- `app.py`  
  This is the core file of the application. It initializes the Flask app and is responsible for defining all routes, handling user authentication, managing inventory logic such as product registration and stock updates, and communicating with the SQLite database. It acts as the central point connecting the frontend, backend, and database.

- `templates/`  
  This directory contains all HTML templates used to render the web pages of the system. The templates are rendered dynamically by Flask and receive data from the backend.
  - `layout.html`: Base template that defines the general page structure and layout shared across the application.
  - `login.html`: Login page where users authenticate to access the system.
  - `register.html`: User registration page for creating new accounts.
  - `dashboard.html`: Main dashboard displaying general inventory statistics and recent activity.
  - `products.html`: Displays the list of registered products and allows users to view inventory information.
  - `register_products.html`: Page used to register new products into the inventory.
  - `register_outputs.html`: Page used to register product outputs, such as sales or stock removals.
  - `report.html`: Displays reports of inventory movements, including product entries and outputs with timestamps.

- `static/`  
  This directory stores all static files used by the application.
  - `icon.ico`: Application icon used in the browser.
  - `styles.css`: Defines the visual style, layout, and overall appearance of the system.
  - `images/`:
    - `logo_imagem.png`: Logo image displayed on the system’s pages.

- `estoque.db`  
  SQLite database file that stores all persistent data used by the application, including user accounts, registered products, stock quantities, and inventory movement records.

## Future Improvements

Several improvements could be made to expand the system in the future. These include implementing user roles with different permission levels, integrating barcode scanners to speed up product registration, and synchronizing the inventory with online sales platforms. Additional reporting features, such as date filters and data export options, could further improve inventory analysis and support better decision-making. Finally, the user interface could be refined to enhance usability and improve the overall user experience.

## Conclusion

BONFS Inventory Control was built to solve a real inventory control problem faced by my construction materials company. The system focuses on organizing products, tracking stock movements, and reducing errors that were common with manual control methods. Although there are still features that can be improved or expanded, the application already fulfills its main purpose and can be effectively used as a foundation for future enhancements in a real business environment.
