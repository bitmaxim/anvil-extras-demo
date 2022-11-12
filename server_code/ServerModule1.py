import anvil.tables as tables
import anvil.tables.query as q
from anvil.tables import app_tables
import anvil.server
from anvil.pdf import PDFRenderer


@anvil.server.callable
def create_pdf():
    # Create a pdf from the 'PDFTemplate' form
    renderer = PDFRenderer(filename="print.pdf", 
                           landscape=False, 
                           margins=2.54,                            
                           page_size="letter", 
                           quality="default", 
                           scale=1.0)
    pdf = renderer.render_form('PageBreakDemo.PDFTemplate')
    return pdf