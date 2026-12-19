# CS-340 Client/Server Development — Portfolio (Grazioso Salvare Dashboard)

This repository contains my final portfolio artifacts for CS-340 (Client/Server Development) at Southern New Hampshire University: the interactive dashboard notebook (`ProjectTwoDashboard.ipynb`), the reusable Python CRUD module (`CRUD_Python_Module.py`), and the Project Two README document (`Client-Server Development_7-2 Project Two README_Abdel S Ortiz_12-13-2026.docx`).

> **Note:** Database credentials in `ProjectTwoDashboard.ipynb` have been replaced with a placeholder (`YOUR_PASSWORD`) for public portfolio sharing.

## Portfolio Reflection

### How do you write programs that are maintainable, readable, and adaptable?

To write programs that are maintainable, readable, and adaptable, I separate responsibilities into small, focused modules, follow Python style conventions (PEP 8), use descriptive names for classes, methods, and variables, and clearly document inputs, outputs, and error handling. In Project One, I encapsulated the MongoDB connection logic and the create, read, update, and delete operations inside the `AnimalShelter` class in `CRUD_Python_Module.py`.

Working this way provided clear advantages in Project Two: the Dash dashboard code did not need to duplicate connection setup or raw PyMongo calls, and instead invoked the `read()` method with the query dictionary for each rescue filter. That kept the Model-View-Controller (MVC) architecture clean, simplified debugging by isolating database behavior in a single file, and made it easy to update queries or dashboard widgets without breaking other parts of the application. In the future, this same CRUD module can be reused with minimal changes to the connection parameters and collection name for any MongoDB-backed application, such as an inventory system, a Flask or FastAPI web service, an internal reporting dashboard, or an automated data ingestion and cleanup script.

### How do you approach a problem as a computer scientist?

As a computer scientist, I approach a problem by breaking it into measurable requirements, inspecting the actual data before writing code, and validating each layer independently before integrating the full system. For Grazioso Salvare, I started by examining the structure of the Austin Animal Center dataset and translating the rescue specification table (Water Rescue, Mountain or Wilderness Rescue, and Disaster or Individual Tracking) into exact MongoDB filters on breed, sex, and age range in weeks. I then verified the actual record counts in the database before connecting the queries to the interactive data table, geolocation map, and breed distribution pie chart in Dash.

Unlike earlier assignments in other courses that focused on isolated algorithms or console scripts with static inputs, this project required designing a full client/server application combining NoSQL storage, role-based authentication, a reusable data-access module, and a reactive web interface built for a real client scenario. In future client database projects, I would apply the same techniques: define use cases and query patterns before finalizing the data model, inspect data quality (null values, field types, and duplicates) early, enforce least-privilege database accounts, index frequently queried fields, and test queries or aggregation pipelines independently before wiring them to the front end.

### What do computer scientists do, and why does it matter?

Computer scientists design, build, and optimize software and data systems that turn raw or scattered information into reliable tools for solving real-world problems. This work matters because it automates error-prone manual tasks, scales operations securely, and transforms large datasets into clear, timely decisions.

For an organization like Grazioso Salvare, a structured database paired with an interactive dashboard eliminates the need to manually sift through thousands of shelter records in spreadsheets. With a single click, staff can filter candidate rescue dogs by rescue category, compare breed distributions, and locate each shelter on a map. That reduces search time, improves accuracy when selecting animals for training, and allows the organization to dedicate more time and resources to its core search-and-rescue mission.
