import reflex as rx
from app.states.admin_state import AdminState
from app.components.sidebar import top_nav
from app.components.admin_table import admin_table


def index() -> rx.Component:
    return rx.el.div(
        top_nav(),
        rx.el.main(
            rx.match(
                AdminState.current_page,
                ("Admin Management", admin_table()),
                (
                    "User Management",
                    rx.el.div(
                        "User Management Content",
                        class_name="p-4 md:p-6 bg-white rounded-lg shadow-sm border border-gray-200",
                    ),
                ),
                (
                    "List Project",
                    rx.el.div(
                        "List Project Content",
                        class_name="p-4 md:p-6 bg-white rounded-lg shadow-sm border border-gray-200",
                    ),
                ),
                rx.el.div(
                    "Select a page",
                    class_name="p-4 md:p-6 bg-white rounded-lg shadow-sm border border-gray-200",
                ),
            ),
            class_name="w-full px-4 md:px-6",
        ),
        class_name="font-['Inter'] flex flex-col min-h-screen w-full bg-gray-50",
    )


app = rx.App(
    theme=rx.theme(appearance="light"),
    head_components=[
        rx.el.link(rel="preconnect", href="https://fonts.googleapis.com"),
        rx.el.link(rel="preconnect", href="https://fonts.gstatic.com", cross_origin=""),
        rx.el.link(
            href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap",
            rel="stylesheet",
        ),
    ],
)
app.add_page(index, route="/")