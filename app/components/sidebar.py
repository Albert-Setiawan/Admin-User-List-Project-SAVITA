import reflex as rx
from app.states.admin_state import AdminState


def nav_item(item: dict) -> rx.Component:
    return rx.el.button(
        rx.icon(
            item["icon"],
            class_name=rx.cond(
                AdminState.current_page == item["label"],
                "w-4 h-4 mr-2 text-white",
                "w-4 h-4 mr-2 text-gray-600 group-hover:text-blue-600 transition-colors",
            ),
        ),
        rx.el.span(item["label"]),
        class_name=rx.cond(
            AdminState.current_page == item["label"],
            "flex items-center px-4 py-2 rounded-lg bg-blue-500 text-white text-sm font-semibold shadow-md transition-all",
            "flex items-center px-4 py-2 rounded-lg bg-white text-gray-600 text-sm font-medium hover:bg-gray-100 transition-all group",
        ),
        on_click=AdminState.set_page(item["label"]),
    )


def top_nav() -> rx.Component:
    return rx.el.nav(
        rx.el.div(
            rx.foreach(AdminState.nav_items, nav_item),
            class_name="flex items-center gap-2 p-2 bg-white rounded-lg border border-gray-200",
        ),
        class_name="w-full p-4 md:p-6",
    )