import reflex as rx
from typing import TypedDict


class Admin(TypedDict):
    id: str
    name: str
    email: str
    role: str
    division: str


class AdminState(rx.State):
    nav_items: list[dict[str, str]] = [
        {"label": "Admin Management", "icon": "user-cog", "href": "#"},
        {"label": "User Management", "icon": "users", "href": "#"},
        {"label": "List Project", "icon": "list-checks", "href": "#"},
    ]
    current_page: str = "Admin Management"
    admins: list[Admin] = [
        {
            "id": "a001234",
            "name": "Admin Savita",
            "email": "savita@example.com",
            "role": "admin_savita",
            "division": "SAVITA",
        },
        {
            "id": "a002345",
            "name": "John Doe",
            "email": "john.doe@example.com",
            "role": "dtmc_ml",
            "division": "DTMC",
        },
        {
            "id": "a003456",
            "name": "Jane Smith",
            "email": "jane.smith@example.com",
            "role": "dtmc_ml",
            "division": "DTMC",
        },
    ]
    search_query: str = ""

    @rx.var
    def filtered_admins(self) -> list[Admin]:
        if not self.search_query:
            return self.admins
        query = self.search_query.lower()
        return [
            admin
            for admin in self.admins
            if query in admin["name"].lower()
            or query in admin["id"].lower()
            or query in admin["role"].lower()
            or (query in admin["division"].lower())
        ]

    @rx.event
    def set_page(self, page: str):
        self.current_page = page

    @rx.event
    def set_search_query(self, query: str):
        self.search_query = query