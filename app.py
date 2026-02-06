from flask import Flask, render_template, request, redirect, url_for
import csv
import os

app = Flask(__name__)

DATA_FILE = 'data/roasts.csv'

# Country to flag emoji mapping
COUNTRY_FLAGS = {
    'afghanistan': '🇦🇫', 'albania': '🇦🇱', 'algeria': '🇩🇿', 'andorra': '🇦🇩', 'angola': '🇦🇴',
    'argentina': '🇦🇷', 'armenia': '🇦🇲', 'australia': '🇦🇺', 'austria': '🇦🇹', 'azerbaijan': '🇦🇿',
    'bahamas': '🇧🇸', 'bahrain': '🇧🇭', 'bangladesh': '🇧🇩', 'barbados': '🇧🇧', 'belarus': '🇧🇾',
    'belgium': '🇧🇪', 'belize': '🇧🇿', 'benin': '🇧🇯', 'bhutan': '🇧🇹', 'bolivia': '🇧🇴',
    'bosnia': '🇧🇦', 'botswana': '🇧🇼', 'brazil': '🇧🇷', 'brunei': '🇧🇳', 'bulgaria': '🇧🇬',
    'burkina faso': '🇧🇫', 'burundi': '🇧🇮', 'cambodia': '🇰🇭', 'cameroon': '🇨🇲', 'canada': '🇨🇦',
    'cape verde': '🇨🇻', 'central african republic': '🇨🇫', 'chad': '🇹🇩', 'chile': '🇨🇱', 'china': '🇨🇳',
    'colombia': '🇨🇴', 'comoros': '🇰🇲', 'congo': '🇨🇬', 'costa rica': '🇨🇷', 'croatia': '🇭🇷',
    'cuba': '🇨🇺', 'cyprus': '🇨🇾', 'czech republic': '🇨🇿', 'denmark': '🇩🇰', 'djibouti': '🇩🇯',
    'dominica': '🇩🇲', 'dominican republic': '🇩🇴', 'east timor': '🇹🇱', 'ecuador': '🇪🇨', 'egypt': '🇪🇬',
    'el salvador': '🇸🇻', 'equatorial guinea': '🇬🇶', 'eritrea': '🇪🇷', 'estonia': '🇪🇪', 'ethiopia': '🇪🇹',
    'fiji': '🇫🇯', 'finland': '🇫🇮', 'france': '🇫🇷', 'gabon': '🇬🇦', 'gambia': '🇬🇲',
    'georgia': '🇬🇪', 'germany': '🇩🇪', 'ghana': '🇬🇭', 'greece': '🇬🇷', 'grenada': '🇬🇩',
    'guatemala': '🇬🇹', 'guinea': '🇬🇳', 'guinea-bissau': '🇬🇼', 'guyana': '🇬🇾', 'haiti': '🇭🇹',
    'honduras': '🇭🇳', 'hungary': '🇭🇺', 'iceland': '🇮🇸', 'india': '🇮🇳', 'indonesia': '🇮🇩',
    'iran': '🇮🇷', 'iraq': '🇮🇶', 'ireland': '🇮🇪', 'israel': '🇮🇱', 'italy': '🇮🇹',
    'ivory coast': '🇨🇮', 'jamaica': '🇯🇲', 'japan': '🇯🇵', 'jordan': '🇯🇴', 'kazakhstan': '🇰🇿',
    'kenya': '🇰🇪', 'kiribati': '🇰🇮', 'north korea': '🇰🇵', 'south korea': '🇰🇷', 'kosovo': '🇽🇰',
    'kuwait': '🇰🇼', 'kyrgyzstan': '🇰🇬', 'laos': '🇱🇦', 'latvia': '🇱🇻', 'lebanon': '🇱🇧',
    'lesotho': '🇱🇸', 'liberia': '🇱🇷', 'libya': '🇱🇾', 'liechtenstein': '🇱🇮', 'lithuania': '🇱🇹',
    'luxembourg': '🇱🇺', 'madagascar': '🇲🇬', 'malawi': '🇲🇼', 'malaysia': '🇲🇾', 'maldives': '🇲🇻',
    'mali': '🇲🇱', 'malta': '🇲🇹', 'marshall islands': '🇲🇭', 'mauritania': '🇲🇷', 'mauritius': '🇲🇺',
    'mexico': '🇲🇽', 'micronesia': '🇫🇲', 'moldova': '🇲🇩', 'monaco': '🇲🇨', 'mongolia': '🇲🇳',
    'montenegro': '🇲🇪', 'morocco': '🇲🇦', 'mozambique': '🇲🇿', 'myanmar': '🇲🇲', 'namibia': '🇳🇦',
    'nauru': '🇳🇷', 'nepal': '🇳🇵', 'netherlands': '🇳🇱', 'new zealand': '🇳🇿', 'nicaragua': '🇳🇮',
    'niger': '🇳🇪', 'nigeria': '🇳🇬', 'north macedonia': '🇲🇰', 'norway': '🇳🇴', 'oman': '🇴🇲',
    'pakistan': '🇵🇰', 'palau': '🇵🇼', 'palestine': '🇵🇸', 'panama': '🇵🇦', 'papua new guinea': '🇵🇬',
    'paraguay': '🇵🇾', 'peru': '🇵🇪', 'philippines': '🇵🇭', 'poland': '🇵🇱', 'portugal': '🇵🇹',
    'qatar': '🇶🇦', 'romania': '🇷🇴', 'russia': '🇷🇺', 'rwanda': '🇷🇼', 'saint kitts and nevis': '🇰🇳',
    'saint lucia': '🇱🇨', 'saint vincent': '🇻🇨', 'samoa': '🇼🇸', 'san marino': '🇸🇲', 'sao tome': '🇸🇹',
    'saudi arabia': '🇸🇦', 'senegal': '🇸🇳', 'serbia': '🇷🇸', 'seychelles': '🇸🇨', 'sierra leone': '🇸🇱',
    'singapore': '🇸🇬', 'slovakia': '🇸🇰', 'slovenia': '🇸🇮', 'solomon islands': '🇸🇧', 'somalia': '🇸🇴',
    'south africa': '🇿🇦', 'south sudan': '🇸🇸', 'spain': '🇪🇸', 'sri lanka': '🇱🇰', 'sudan': '🇸🇩',
    'suriname': '🇸🇷', 'sweden': '🇸🇪', 'switzerland': '🇨🇭', 'syria': '🇸🇾', 'taiwan': '🇹🇼',
    'tajikistan': '🇹🇯', 'tanzania': '🇹🇿', 'thailand': '🇹🇭', 'togo': '🇹🇬', 'tonga': '🇹🇴',
    'trinidad and tobago': '🇹🇹', 'tunisia': '🇹🇳', 'turkey': '🇹🇷', 'turkmenistan': '🇹🇲', 'tuvalu': '🇹🇻',
    'uganda': '🇺🇬', 'ukraine': '🇺🇦', 'united arab emirates': '🇦🇪', 'uae': '🇦🇪', 'united kingdom': '🇬🇧',
    'uk': '🇬🇧', 'united states': '🇺🇸', 'usa': '🇺🇸', 'uruguay': '🇺🇾', 'uzbekistan': '🇺🇿',
    'vanuatu': '🇻🇺', 'vatican': '🇻🇦', 'venezuela': '🇻🇪', 'vietnam': '🇻🇳', 'yemen': '🇾🇪',
    'zambia': '🇿🇲', 'zimbabwe': '🇿🇼'
}


def get_flag_emoji(country):
    """Get flag emoji for a country name"""
    if not country:
        return ''
    # Normalize the country name
    country_lower = country.strip().lower()
    flag = COUNTRY_FLAGS.get(country_lower, '')
    return flag


@app.template_filter('with_flag')
def with_flag_filter(origin):
    """Jinja2 filter to add flag emoji to origin"""
    if not origin:
        return ''
    flag = get_flag_emoji(origin)
    if flag:
        return f"{flag} {origin}"
    return origin


def read_roasts():
    """Read all roasts from CSV file"""
    roasts = []
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, 'r', newline='', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            roasts = list(reader)
    return roasts


def write_roasts(roasts):
    """Write roasts to CSV file"""
    fieldnames = ['id', 'name', 'roast_level', 'origin', 'roast_date', 'rating', 'weight_in', 'weight_out', 'notes']
    with open(DATA_FILE, 'w', newline='', encoding='utf-8') as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(roasts)


def get_next_id():
    """Get next available ID"""
    roasts = read_roasts()
    if not roasts:
        return 1
    return max(int(roast['id']) for roast in roasts) + 1


@app.route('/')
def index():
    """List all roasts"""
    roasts = read_roasts()
    return render_template('index.html', roasts=roasts)


@app.route('/roast/<int:roast_id>')
def view_roast(roast_id):
    """View a single roast"""
    roasts = read_roasts()
    roast = next((r for r in roasts if int(r['id']) == roast_id), None)
    if not roast:
        return "Roast not found", 404
    return render_template('view.html', roast=roast)


@app.route('/roast/new', methods=['GET', 'POST'])
def create_roast():
    """Create a new roast"""
    if request.method == 'POST':
        roasts = read_roasts()
        new_roast = {
            'id': str(get_next_id()),
            'name': request.form.get('name', ''),
            'roast_level': request.form.get('roast_level', ''),
            'origin': request.form.get('origin', ''),
            'roast_date': request.form.get('roast_date', ''),
            'rating': request.form.get('rating', ''),
            'weight_in': request.form.get('weight_in', ''),
            'weight_out': request.form.get('weight_out', ''),
            'notes': request.form.get('notes', '')
        }
        roasts.append(new_roast)
        write_roasts(roasts)
        return redirect(url_for('index'))
    return render_template('form.html', roast=None, action='Create')


@app.route('/roast/<int:roast_id>/edit', methods=['GET', 'POST'])
def edit_roast(roast_id):
    """Edit an existing roast"""
    roasts = read_roasts()
    roast = next((r for r in roasts if int(r['id']) == roast_id), None)
    
    if not roast:
        return "Roast not found", 404
    
    if request.method == 'POST':
        roast['name'] = request.form.get('name', '')
        roast['roast_level'] = request.form.get('roast_level', '')
        roast['origin'] = request.form.get('origin', '')
        roast['roast_date'] = request.form.get('roast_date', '')
        roast['rating'] = request.form.get('rating', '')
        roast['weight_in'] = request.form.get('weight_in', '')
        roast['weight_out'] = request.form.get('weight_out', '')
        roast['notes'] = request.form.get('notes', '')
        write_roasts(roasts)
        return redirect(url_for('view_roast', roast_id=roast_id))
    
    return render_template('form.html', roast=roast, action='Edit')


@app.route('/roast/<int:roast_id>/delete', methods=['POST'])
def delete_roast(roast_id):
    """Delete a roast"""
    roasts = read_roasts()
    roasts = [r for r in roasts if int(r['id']) != roast_id]
    write_roasts(roasts)
    return redirect(url_for('index'))


if __name__ == '__main__':
    app.run(host='127.0.0.1', port=5000, debug=False)
