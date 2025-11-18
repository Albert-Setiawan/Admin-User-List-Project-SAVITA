import reflex as rx
from app.states.admin_state import AdminState


def role_badge(role: str) -> rx.Component:
    return rx.el.span(
        role,
        class_name=rx.cond(
            role == "admin_savita",
            "px-2 py-1 text-xs font-medium text-purple-600 bg-purple-100 rounded-md w-fit",
            "px-2 py-1 text-xs font-medium text-blue-600 bg-blue-100 rounded-md w-fit",
        ),
    )


def division_badge(division: str) -> rx.Component:
    return rx.el.span(
        division,
        class_name="px-2 py-1 text-xs font-medium text-gray-600 bg-gray-100 rounded-md w-fit",
    )


def admin_table() -> rx.Component:
    return rx.el.div(
        rx.el.div(
            rx.el.h1("Admin Management", class_name="text-2xl font-bold text-gray-900"),
            rx.el.p(
                "Manage admin roles and permissions",
                class_name="text-gray-500 text-sm mt-1",
            ),
        ),
        rx.el.input(
            placeholder="Search by name or ID...",
            on_change=AdminState.set_search_query.debounce(300),
            class_name="w-full md:w-1/3 bg-transparent text-sm placeholder-gray-400 py-2",
        ),
        rx.el.div(
            rx.el.table(
                rx.el.thead(
                    rx.el.tr(
                        rx.el.th(
                            "Admin",
                            class_name="px-6 py-3 text-left text-xs font-medium text-gray-400 uppercase tracking-wider",
                        ),
                        rx.el.th(
                            "Role",
                            class_name="px-6 py-3 text-left text-xs font-medium text-gray-400 uppercase tracking-wider",
                        ),
                        rx.el.th(
                            "Division",
                            class_name="px-6 py-3 text-left text-xs font-medium text-gray-400 uppercase tracking-wider",
                        ),
                        rx.el.th(
                            "Actions",
                            class_name="px-6 py-3 text-right text-xs font-medium text-gray-400 uppercase tracking-wider",
                        ),
                    )
                ),
                rx.el.tbody(
                    rx.foreach(
                        AdminState.filtered_admins,
                        lambda admin: rx.el.tr(
                            rx.el.td(
                                rx.el.div(
                                    rx.el.div(
                                        rx.el.p(
                                            admin["name"],
                                            class_name="font-semibold text-gray-800 text-sm",
                                        ),
                                        rx.el.p(
                                            admin["id"],
                                            class_name="text-xs text-gray-500",
                                        ),
                                    )
                                ),
                                class_name="px-6 py-4 whitespace-nowrap",
                            ),
                            rx.el.td(
                                role_badge(admin["role"]),
                                class_name="px-6 py-4 whitespace-nowrap",
                            ),
                            rx.el.td(
                                division_badge(admin["division"]),
                                class_name="px-6 py-4 whitespace-nowrap",
                            ),
                            rx.el.td(
                                rx.el.div(
                                    rx.el.button(
                                        rx.icon(
                                            "settings",
                                            class_name="w-5 h-5 text-gray-400 hover:text-blue-600",
                                        ),
                                        class_name="p-1",
                                    ),
                                    rx.el.button(
                                        rx.icon(
                                            "trash-2",
                                            class_name="w-5 h-5 text-gray-400 hover:text-red-600",
                                        ),
                                        class_name="p-1",
                                    ),
                                    class_name="flex justify-end gap-2",
                                ),
                                class_name="px-6 py-4 whitespace-nowrap text-right",
                            ),
                        ),
                    ),
                    class_name="bg-white divide-y divide-gray-200",
                ),
                class_name="min-w-full table-auto",
            ),
            class_name="overflow-x-auto",
        ),
        class_name="flex flex-col gap-4 bg-white border border-gray-200 rounded-lg shadow-sm p-6",
    )