import flet as ft
import os
base_dir = os.path.dirname(os.path.abspath(__file__))
import os

video_path = os.path.join(
    os.path.dirname(os.path.abspath(__file__)),
    "assets",
    "project_presentation.mp4"
)



def main(page: ft.Page):
     page.bgcolor = "#18837A"
     page.assets_dir = "assets"
    # Page settings
     page.title = "My Engineering Portfolio"
     page.theme_mode = "grey"
     page.padding = 30
     page.scroll = "adaptive"
    
    # ========== NAVIGATION BAR ==========
     def navigate_to(e, section):
        page.controls.clear()
        if section == "home":
            show_home()
        elif section == "timeline":
            show_timeline()
        elif section == "matlab":
            show_matlab()
        elif section == "blog":
            show_blog()
        elif section == "github":
            show_github()
        elif section == "contact":
            show_contacts()
    
     def create_navbar():
        return ft.Container(
            content=ft.Row([
                ft.TextButton("Home", on_click=lambda e: navigate_to(e, "home")),
                ft.TextButton("Timeline", on_click=lambda e: navigate_to(e, "timeline")),
                ft.TextButton("MATLAB Hub", on_click=lambda e: navigate_to(e, "matlab")),
                ft.TextButton("Technical Blog", on_click=lambda e: navigate_to(e, "blog")),
                ft.TextButton("GitHub Evidence", on_click=lambda e: navigate_to(e, "github")),
                ft.TextButton("Contact", on_click=lambda e: navigate_to(e, "contact")),
            ], alignment="space-around"),
            bgcolor="#973081",
            padding=15,
            border_radius=8,
        )
    
     # ========== HOME PAGE ==========
     def show_home():
          page.controls.clear()

          page.add(
              create_navbar(),

              ft.Container(
                  content=ft.Column(
                      [
                          ft.Text(
                          "HELLO! WELCOME TO",
                          size=40,
                          weight="bold",
                           color="purple",
                          text_align=ft.TextAlign.CENTER,
                    ),

                         ft.CircleAvatar(
                            radius=80,
                            foreground_image_src="profile.jpg"
                    ),

                          ft.Text(
                            "Tangi N Nambinga Portfolio",
                             size=25,
                             weight="bold",
                             color="dark purple",
                             text_align=ft.TextAlign.CENTER,
                    ),

                           ft.Text(
                             "2nd Year Electrical Engineering Student",
                              size=18,
                              weight="bold",
                              color="dark purple",
                              text_align=ft.TextAlign.CENTER,
                    ),

                           ft.Text(
                             "Student Number: 225055805",
                              size=17,
                             weight="bold",
                             color=" dark purple",
                             text_align=ft.TextAlign.CENTER,
                    ),

                          ft.Text(
                             "UNIVERSITY OF NAMIBIA",
                             size=16,
                             weight="bold",
                             color="dark purple",
                             text_align=ft.TextAlign.CENTER,
                    ),

                          ft.Divider(height=30),

                          ft.Text(
                            "I am a motivated Electrical Engineering student with a strong interest in problem-solving, innovation, and technology. I have developed solid knowledge in circuit analysis, engineering mathematics, and programming using Python and MATLAB, and I enjoy applying these skills to practical engineering problems. I am committed to continuous learning and professional growth as I work toward becoming a skilled engineer who contributes to innovative and sustainable solutions.",
                             size=15,
                             text_align=ft.TextAlign.CENTER,
                    ),
                     ],
                     horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            ),
             
            padding=20,
        ),
    )
    # ========== TIMELINE PAGE ==========
     def show_timeline():
        page.clean()

        timeline_data = [
        {
            "week": "Week 1-2",
            "desc": "Group formation",
            "details": ["GitHub setup", "Researched Flet framework", "Firebase work"]
        },
        {
            "week": "Week 3-4",
            "desc": "Pitch Week",
            "details": ["Presented ideas", "Finalised approved concept"]
        },
        {
            "week": "Week 5-8",
            "desc": "SRS Phase",
            "details": ["Requirements analysis", "Firebase data model", "Diagrams"]
        },
        {
            "week": "Week 9-12",
            "desc": "UI/UX Design",
            "details": ["Figma prototypes", "User interface design"]
        },
        {
            "week": "Week 13",
            "desc": "Final Presentation",
            "details": ["Final project demo"]
        }
    ]

        timeline_widgets = []

        for item in timeline_data:
             timeline_widgets.append(
            ft.Card(
                content=ft.Container(
                    content=ft.Column([
                        ft.Row([
                            ft.Icon(ft.Icons.CALENDAR_MONTH, color="#2196F3"),
                            ft.Text(item["week"], size=18, weight="bold"),
                            ft.Text(item["desc"], size=16, color="#666"),
                        ]),
                        ft.Column([
                            ft.Text(f"• {d}", size=13) for d in item["details"]
                        ]),
                    ]),
                    padding=15,
                ),
                margin=10,
            )
        )

        page.add(
        create_navbar(),
        ft.Container(
            content=ft.Column(
                [
                    ft.Text("📅 Project Timeline", size=30, weight="bold"),
                    ft.Divider(),
                    ft.Column(timeline_widgets, spacing=10),
                ],
                scroll=ft.ScrollMode.AUTO
            ),
            padding=20,
        )
    )
    
    # ========== MATLAB ACHIEVEMENT HUB ==========
     def show_matlab():
         page.controls.clear()

         courses = [
        "MATLAB Onramp",
        "Simulink Onramp",
        "Make and Manipulate Matrices",
        "Calculations with Vectors and Matrices",
        "Explore Data with Matlab Plots",
    ]

         course_cards = []

         for idx, course in enumerate(courses, 1):
             course_cards.append(
            ft.Row([
                ft.Icon(ft.Icons.CHECK_CIRCLE, color="green", size=20),
                ft.Text(f"{idx}. {course}", size=14, expand=True),
                ft.Text("✅ Completed", size=12, color="purple"),
            ])
        )

         page.add(
        create_navbar(),
        ft.Container(
            content=ft.Column([
                ft.Text("🏆 MATLAB Achievement Hub", size=30, weight="bold"),
                ft.Divider(),

                ft.ProgressBar(value=1.0, width=500, color="green"),
                ft.Text(
                    "Progress: 5/5 Courses (100%)",
                    size=14,
                    weight="bold",
                    color="green",
                ),

                ft.Container(height=20),
                ft.Card(
                   content=ft.Container(
                     content=ft.Column([
                         ft.Text("📜 MATLAB Certificates", size=18, weight="bold"),

                          ft.Text("MATLAB Onramp", weight="bold"),
                          ft.Image(src="matlab onramp.png", width=700),

                          ft.Text("Simulink Onramp", weight="bold"),
                          ft.Image(src="simulink onramp.png", width=700),

                          ft.Text("Make and Manipulate Matrices", weight="bold"),
                          ft.Image(src="make and manipulate matrices.png", width=700),

                          ft.Text("Calculations with Vectors and Matrices", weight="bold"),
                          ft.Image(src="calculations with vectors and matrices.png", width=700),

                          ft.Text("Explore Data with Matlab Plots", weight="bold"),
                          ft.Image(src="explore data with matlab plots.png", width=700),
        ]),
        padding=20,
    ),
),


                ft.Text("✅ Completed Courses:", size=18, weight="bold"),
                ft.Column(course_cards, spacing=8),
            ]),
            padding=20,
        ),
    )
    # ========== TECHNICAL BLOG ==========
     def show_blog():
        page.add(
         create_navbar(),
        ft.Container(
            content=ft.Column([
                ft.Text("✍️ Technical Blog", size=30, weight="bold"),
                ft.Text("'Confidence in Concepts' - Engineering explanations", size=14),
                ft.Divider(),

                # Blog Post 1
                ft.Card(
                    content=ft.Container(
                        content=ft.Column([
                            ft.Text(
                                "📚 What I Learned This Semester",
                                size=20,
                                weight="bold"
                            ),

                            ft.Text(
                                "Throughout this semester, I developed valuable skills in programming, engineering problem-solving, and software development. I gained practical experience using MATLAB for mathematical computations, matrix operations, data visualization, and algorithm development. I also learned how to use Python and the Flet framework to create interactive web applications, while GitHub helped me understand version control and collaborative software development. Working on our semester project strengthened my ability to work in a team, manage technical tasks, and apply engineering concepts to real-world problems.",
                                size=14,
                            ),
                        ]),
                        padding=20,
                    ),
                ),

                ft.Card(
                    content=ft.Container(
                        content=ft.Column([
                            ft.Text(
                                "🧮 Formula Used in the Project",
                                size=20,
                                weight="bold"
                            ),

                           ft.Text(
                                 "The project used blasting design calculations to determine burden, spacing, hole depth, sub-drilling and explosive requirements.",
                                  size=14,
                      ),

                      ft.Container(
                         content=ft.Column([
                            ft.Text(
                                 "We = (B × S × H) × PF",
                                  size=24,
                                 weight="bold",
                     ),
                     ft.Text(
                        "Total Quantity of Explosives",
                         italic=True,
                          size=12,
                   ),

                     ft.Divider(),

                    ft.Text("B = d × K", size=18, weight="bold"),
                    ft.Text("Burden Calculation", size=12),

                    ft.Text("S = B × 1.25", size=18, weight="bold"),
                    ft.Text("Spacing", size=12),

                    ft.Text("H = B × 2.5", size=18, weight="bold"),
                    ft.Text("Hole Depth", size=12),

                    ft.Text("J = B × 0.3", size=18, weight="bold"),
                    ft.Text("Sub-drilling", size=12),

                    ft.Text("PF = Q / V", size=18, weight="bold"),
                    ft.Text("Power Factor", size=12),

                    ft.Text("SC = Q / V", size=18, weight="bold"),
                 ft.Text("Specific Charge", size=12),
       ]),
        bgcolor="#E8F5E9",
        padding=15,
        border_radius=8,
),
                        ]),
                        padding=20,
                    ),
                ),

                # Blog Post 3
                ft.Card(
                    content=ft.Container(
                        content=ft.Column([
                            ft.Text(
                                "💡 My Contribution to the semester",
                                size=20,
                                weight="bold"
                            ),

                            ft.Text(
                                "I was responsible for Firebase integration, research, and supporting the development of the semester project. My work focused on ensuring that data could be stored and managed effectively while contributing to the overall functionality of the application.",
                                size=14,
                            ),
                        ]),
                        padding=20,
                    ),
                ),

                # Blog Post 4 #
                ft.Card(
    content=ft.Container(
        content=ft.Column([
            ft.Text(
                "🎥 Semester Project Presentation",
                size=20,
                weight="bold"
            ),

            ft.Text(
                "The video below demonstrates my project work and contribution.",
                size=14,
            ),

            ft.Container(height=10),

            ft.Container(
                content=ft.ElevatedButton(
                    "▶ Play Semester Video",
                    on_click=lambda e: os.startfile(video_path)
                )
            ),

        ]),
        padding=20,
    ),
),
                              
            ]),   # ✅ CLOSE Column
        ),       # ✅ CLOSE Container
    )           # ✅ CLOSE page.add
    # ========== GITHUB EVIDENCE PAGE ==========
     def show_github():
         page.clean()

         page.add(
        create_navbar(),

        ft.Container(
            content=ft.Column(
                [
                    ft.Text("🐙 GitHub Evidence", size=30, weight="bold"),
                    ft.Text("My contribution to the semester project", size=14),
                    ft.Divider(),
                    ft.Card(
    content=ft.Container(
        content=ft.Column(
            [
                ft.Text("📸 GitHub Commit Evidence", size=18, weight="bold"),
                ft.Image(src="github commit history.png",width=700),
                    
                         
                        ft.Text(
                            "This shows my commit history and contribution to the project repository.",
                            size=12,
                            italic=True
                ),
            ]
        ),
        padding=15,
    ),
    margin=10,
),

                    # ===== CONTRIBUTION =====
                    ft.Card(
                        content=ft.Container(
                            content=ft.Column(
                                [
                                    ft.Text("🔥 My Contribution", size=18, weight="bold"),

                                    ft.Text("• Worked on Firebase integration for the application"),
                                    ft.Text("• Assisted in setting up backend authentication and data handling"),
                                    ft.Text("• Helped connect the app to Firebase services"),
                                    ft.Text("• Collaborated with the team to ensure data was stored and retrieved correctly"),
                                ]
                            ),
                            padding=15,
                        ),
                        margin=10,
                    ),

                    # ===== IMPACT =====
                    ft.Card(
                        content=ft.Container(
                            content=ft.Column(
                                [
                                    ft.Text("📌 Engineering Impact Summary", size=18, weight="bold"),

                                    ft.Text(
                                        "My contribution focused on integrating Firebase into the system, "
                                        "which improved data storage, authentication, and real-time access. "
                                        "This helped ensure that the application could reliably manage user data "
                                        "and communicate with the backend, making the system more functional and stable."
                                    ),
                                ]
                            ),
                            padding=15,
                        ),
                        margin=10,
                    ),
                ],
                scroll=ft.ScrollMode.AUTO
            ),
            padding=20,
        )
    )
        # ========== CONTACTS PAGE ==========
     def show_contacts():
       page.add(
        create_navbar(),
        ft.Container(
            content=ft.Column([
                ft.Text(
                    "📞 Contact Me",
                    size=30,
                    weight=ft.FontWeight.BOLD,
                ),

                ft.Divider(),

                ft.Row([
                    ft.Icon(ft.Icons.EMAIL, size=30),
                    ft.Text("nambingatangi9@gmail.com", size=18),
                ]),

                ft.Row([
                    ft.Icon(ft.Icons.PHONE, size=30),
                    ft.Text("+264 817484483", size=18),
                ]),

                ft.Row([
                    ft.Icon(ft.Icons.CODE, size=30),
                    ft.TextButton(
                        "GitHub: nambingatangi9_source",
                        url="https://github.com/nambingatangi9_source",
                    ),
                ]),

                ft.Row([
                    ft.Icon(ft.Icons.WORK, size=30),
                    ft.TextButton(
                        "LinkedIn: linkedin.com/in/tangi-nambinga",
                        url="https://linkedin.com/in/tangi-nambinga",
                    ),
                ]),
            ],
            spacing=20),
            padding=30,
        )
    )
    
    # Start with home page
     show_home()

# Run the app
ft.run(main, assets_dir="assets")