import gi, cairo
gi.require_version("Gdk", "3.0")
gi.require_version("Gtk", "3.0")
from gi.repository import Gtk, GdkPixbuf, Gdk

from scrabble.View.i18n import _

def about_us_scene(on_button_clicked : callable) -> Gtk.Box:
    """ This method displays the about us screen.
        
    :param on_button_clicked: The function to call when a button is clicked
    :type on_button_clicked: callable
    """
    
    # TODO : Implement the display of the about us screen
        
    box = Gtk.Grid()
    box.set_row_homogeneous(True)
    box.set_column_homogeneous(True)
    box.set_name("about-us")
        

    main_box = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=10)

    # Back button
    header_box = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=10)

    back_button = Gtk.Button(label=_("Back"))
    back_button.connect("clicked", on_button_clicked, "menu")
    back_button.get_style_context().add_class("buttons")
    back_button.set_size_request(-1, -1)  # Prevent resizing
    header_box.pack_start(back_button, False, False, 0)

    members = [
        {"name": "Theo Grandsart", "description": "Titre 1", "photo": "scrabble/resources/images/test.jpg"},
        {"name": "Romain Wach", "description": "Titre 2", "photo": "scrabble/resources/images/test.jpg"},
        {"name": "Maxime Terrien", "description": "Titre 3", "photo": "scrabble/resources/images/test.jpg"},
        {"name": "Kenzo Farrugia", "description": "Titre 4", "photo": "scrabble/resources/images/test.jpg"},
        {"name": "Bastien Prevot", "description": "Titre 5", "photo": "scrabble/resources/images/test.jpg"},
        {"name": "Lucas Autret", "description": "Titre 6", "photo": "scrabble/resources/images/test.jpg"}
    ]


    for i, member in enumerate(members, start=0):

        row = i // 3
        column = i % 3

        member_box = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=10)
        member_box.set_name("member-box")
        member_box.set_margin_top(10)
        member_box.set_margin_bottom(10)

        try:
            pixbuf = GdkPixbuf.Pixbuf.new_from_file_at_scale(member["photo"], 120, 120, preserve_aspect_ratio=True)
            photo = CircularImage(pixbuf)
            photo.set_size_request(80, 80)
        except:
            photo = Gtk.Image.new_from_icon_name("image-missing", Gtk.IconSize.DIALOG)

        photo.set_name("member-photo")
        member_box.pack_start(photo, False, False, 0)

        text_box = Gtk.Box(orientation=Gtk.Orientation.VERTICAL)

        title = Gtk.Label(label=member["name"])
        title.set_name("member-title")
        title.set_halign(0)
        title.set_valign(0)


        text_box.pack_start(title, False, False, 0)


        description = Gtk.Label(label=member["description"])
        description.set_name("member-description")
        description.set_halign(0)
        description.set_valign(0)

        text_box.pack_start(description, False, False, 0)


        member_box.pack_start(text_box, True, True, 0)
        box.attach(member_box, column, row, 1, 1)


    main_box.pack_start(header_box, False, False, 0)
    main_box.pack_start(box, True, True, 0)
    
        
    return main_box

class CircularImage(Gtk.DrawingArea):
    def __init__(self, pixbuf):
        super().__init__()
        self.pixbuf = pixbuf
        self.connect("draw", self.on_draw)

    def on_draw(self, widget, cr):
        # Obtenez les dimensions du widget
        allocation = self.get_allocation()
        widget_width = allocation.width
        widget_height = allocation.height

        # Obtenez les dimensions de l'image
        width = self.pixbuf.get_width()
        height = self.pixbuf.get_height()
        radius = min(widget_width, widget_height) / 2  # Rayon basé sur la taille du widget

        # Calculer le centre du widget
        center_x = widget_width / 2
        center_y = widget_height / 2

        # Créez un masque circulaire
        cr.arc(center_x, center_y, radius, 0, 2 * 3.14159)
        cr.clip()

        # Redimensionnez l'image pour qu'elle s'adapte au cercle
        scaled_pixbuf = self.pixbuf.scale_simple(
            int(radius * 2), int(radius * 2), GdkPixbuf.InterpType.BILINEAR
        )

        # Dessinez l'image dans le masque circulaire
        Gdk.cairo_set_source_pixbuf(cr, scaled_pixbuf, center_x - radius, center_y - radius)
        cr.paint()
