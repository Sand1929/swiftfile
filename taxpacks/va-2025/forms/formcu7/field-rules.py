@field_rule(target="va.source_documents.2025_form_cu_7.page_1.field_1", type="date", mode="user_entry")
def cu7_taxable_year_beginning_date(context):
    begin = fact(context, "taxable_year_beginning_date", type="date", label="Taxable year beginning date", description="First day of the taxable year covered by this Consumer's Use Tax return.")
    return value(begin, evidence=[embedded("Taxable Year: Beginning Date")])


@field_rule(target="va.source_documents.2025_form_cu_7.page_1.field_2", type="date", mode="user_entry")
def cu7_taxable_year_ending_date(context):
    end = fact(context, "taxable_year_ending_date", type="date", label="Taxable year ending date", description="Last day of the taxable year covered by this Consumer's Use Tax return.")
    return value(end, evidence=[embedded("Ending Date")])


@field_rule(target="va.source_documents.2025_form_cu_7.page_1.field_3", type="choice", mode="choice")
def cu7_residence_locality_is_city(context):
    cite = embedded("Locality where you legally resided during")
    kind = choice(context, "taxpayer_residence_locality_type", label="Was your locality a city or a county?", description="Whether the locality where you legally resided during the taxable year is a city or a county.", options={"city": "City", "county": "County"})
    if kind == "city":
        return value("city", evidence=[cite, embedded("City or")])
    return no_value(evidence=[cite])


@field_rule(target="va.source_documents.2025_form_cu_7.page_1.field_4", type="choice", mode="choice")
def cu7_residence_locality_is_county(context):
    cite = embedded("Locality where you legally resided during")
    kind = choice(context, "taxpayer_residence_locality_type", label="Was your locality a city or a county?", description="Whether the locality where you legally resided during the taxable year is a city or a county.", options={"city": "City", "county": "County"})
    if kind == "county":
        return value("county", evidence=[cite, embedded("County of:")])
    return no_value(evidence=[cite])


@field_rule(target="va.source_documents.2025_form_cu_7.page_1.field_5", type="text", mode="user_entry")
def cu7_residence_locality_name(context):
    name = fact(context, "taxpayer_residence_locality_name", type="text", label="City or county where you legally resided", description="Name of the Virginia city or county where you legally resided during the taxable year.")
    return value(name, evidence=[embedded("Locality where you legally resided during"), embedded("County of:")])

@field_rule(target="va.source_documents.2025_form_cu_7.page_1.field_6", type="text", mode="user_entry")
def primary_taxpayer_ssn_cu7(context):
    ssn = fact(context, "taxpayer_ssn", type="text", label="Your SSN")
    return value(ssn, evidence=[embedded("Your SSN")])

@field_rule(target="va.source_documents.2025_form_cu_7.page_1.field_7", type="text", mode="user_entry")
def primary_taxpayer_last_name_cu7(context):
    last_name = fact(context, "taxpayer_last_name", type="text", label="Your Last Name")
    return value(last_name, evidence=[embedded("Your Last Name")])

@field_rule(target="va.source_documents.2025_form_cu_7.page_1.field_8", type="text", mode="user_entry")
def primary_taxpayer_first_name_cu7(context):
    first_name = fact(context, "taxpayer_first_name", type="text", label="First Name")
    return value(first_name, evidence=[embedded("First Name")])

@field_rule(target="va.source_documents.2025_form_cu_7.page_1.field_9", type="text", mode="user_entry")
def primary_taxpayer_middle_initial_cu7(context):
    mi = fact(context, "taxpayer_middle_initial", type="text", label="MI")
    return value(mi, evidence=[embedded("MI")])

@field_rule(target="va.source_documents.2025_form_cu_7.page_1.field_10", type="text", mode="user_entry")
def spouse_ssn_cu7(context):
    spouse_ssn = fact(context, "spouse_ssn", type="text", label="Spouse's SSN")
    return value(spouse_ssn, evidence=[embedded("Spouse's SSN")])

@field_rule(target="va.source_documents.2025_form_cu_7.page_1.field_11", type="text", mode="user_entry")
def spouse_last_name_cu7(context):
    spouse_last_name = fact(context, "spouse_last_name", type="text", label="Spouse's Last Name")
    return value(spouse_last_name, evidence=[embedded("Spouse's Last Name")])

@field_rule(target="va.source_documents.2025_form_cu_7.page_1.field_12", type="text", mode="user_entry")
def spouse_first_name_cu7(context):
    spouse_first_name = fact(context, "spouse_first_name", type="text", label="First Name")
    return value(spouse_first_name, evidence=[embedded("First Name")])

@field_rule(target="va.source_documents.2025_form_cu_7.page_1.field_13", type="text", mode="user_entry")
def spouse_middle_initial_cu7(context):
    spouse_mi = fact(context, "spouse_middle_initial", type="text", label="MI")
    return value(spouse_mi, evidence=[embedded("MI")])

@field_rule(target="va.source_documents.2025_form_cu_7.page_1.field_14", type="text", mode="user_entry")
def taxpayer_street_address_cu7(context):
    address = fact(context, "taxpayer_street_address", type="text", label="Address (Number and Street)")
    return value(address, evidence=[embedded("Address (Number and Street)")])

@field_rule(target="va.source_documents.2025_form_cu_7.page_1.field_15", type="text", mode="user_entry")
def taxpayer_city_cu7(context):
    city_name = fact(context, "taxpayer_city", type="text", label="City")
    return value(city_name, evidence=[embedded("City")])

@field_rule(target="va.source_documents.2025_form_cu_7.page_1.field_16", type="text", mode="user_entry")
def taxpayer_state_cu7(context):
    state = fact(context, "taxpayer_state", type="text", label="State")
    return value(state, evidence=[embedded("State")])

@field_rule(target="va.source_documents.2025_form_cu_7.page_1.field_17", type="text", mode="user_entry")
def taxpayer_zip_code_cu7(context):
    zip_code = fact(context, "taxpayer_zip_code", type="text", label="ZIP Code")
    return value(zip_code, evidence=[embedded("ZIP Code")])

@field_rule(target="va.source_documents.2025_form_cu_7.page_1.field_18", type="date", mode="user_entry")
def taxpayer_signature_date_cu7(context):
    sig_date = fact(context, "taxpayer_signature_date", type="date", label="Date")
    return value(sig_date, evidence=[embedded("Date")])

@field_rule(target="va.source_documents.2025_form_cu_7.page_1.field_19", type="text", mode="user_entry")
def taxpayer_phone_number_cu7(context):
    phone = fact(context, "taxpayer_phone_number", type="text", label="Telephone Number")
    return value(phone, evidence=[embedded("Telephone Number")])

@field_rule(target="va.source_documents.2025_form_cu_7.page_1.field_20", type="whole_number", mode="user_entry")
def nonfood_purchases_total_cost_dollars_cu7(context):
    dollars_amt = fact(
        context,
        "nonfood_purchases_total_cost.dollars",
        type="whole_number",
        label="1a. Non-Food Goods and Non-Personal Hygiene Products Total Cost - Dollars",
    )
    return value(
        dollars_amt,
        evidence=[
            embedded("1a. Non-Food Goods and Non-Personal"),
            embedded("Hygiene Products Total Cost........."),
        ],
    )

@field_rule(target="va.source_documents.2025_form_cu_7.page_1.field_21", type="whole_number", mode="user_entry")
def nonfood_purchases_total_cost_cents_cu7(context):
    cents_amt = fact(
        context,
        "nonfood_purchases_total_cost.cents",
        type="whole_number",
        label="1a. Non-Food Goods and Non-Personal Hygiene Products Total Cost - Cents",
    )
    return value(
        cents_amt,
        evidence=[
            embedded("1a. Non-Food Goods and Non-Personal"),
            embedded("Hygiene Products Total Cost........."),
        ],
    )

@field_rule(target="va.source_documents.2025_form_cu_7.page_1.field_22", type="whole_number", mode="user_entry")
def food_purchases_total_cost_dollars_cu7(context):
    dollars_amt = fact(
        context,
        "food_purchases_total_cost.dollars",
        type="whole_number",
        label="1b. Food Goods and Personal Hygiene products Total Costs - Dollars",
    )
    return value(
        dollars_amt,
        evidence=[
            embedded("1b. Food Goods and Personal Hygiene"),
            embedded("products Total Costs_"),
        ],
    )

@field_rule(target="va.source_documents.2025_form_cu_7.page_1.field_23", type="whole_number", mode="user_entry")
def food_purchases_total_cost_cents_cu7(context):
    cents_amt = fact(
        context,
        "food_purchases_total_cost.cents",
        type="whole_number",
        label="1b. Food Goods and Personal Hygiene products Total Costs - Cents",
    )
    return value(
        cents_amt,
        evidence=[
            embedded("1b. Food Goods and Personal Hygiene"),
            embedded("products Total Costs_"),
        ],
    )

@field_rule(
    target="va.source_documents.2025_form_cu_7.page_1.field_24",
    type="whole_number",
    mode="calculated",
    provides="nonfood_purchases_use_tax",
)
def nonfood_purchases_use_tax_dollars_cu7(context):
    form_cite_1 = embedded("2a. Non-Food Goods and Non-Personal")
    form_cite_2 = embedded("Hygiene Products Tax_")
    line_b_cite = instruction(
        "va.source_documents.2025_form_cu_7.section_0003",
        "B. Tax on Non-Food Goods and Non-Personal Hygiene Products Purchased. Multiply\n\nLine A by the applicable rate shown in the Consumer’s Use tax rates section above.\nEnter on Line 2a, Form CU-7.",
    )
    general_cite = instruction(
        "va.source_documents.2025_form_cu_7.section_0002",
        "The general tax rate for Virginia is 5.3% (4.3% state tax and 1% local tax).",
    )
    regional_cite = instruction(
        "va.source_documents.2025_form_cu_7.section_0002",
        "Central Virginia, Hampton Roads, and Northern Virginia regions: There is an additional 0.7% state tax imposed in the localities that make\nup these regions making the tax rate 6% (5% state tax and 1% local tax).",
    )
    historic_triangle_cite = instruction(
        "va.source_documents.2025_form_cu_7.section_0002",
        "Historic Triangle region: There is an additional 1.0% state tax imposed in the localities that make up Historic Triangle, making the rate in\nthis area 7% (6% state tax and 1% local tax).",
    )
    local_option_cite = instruction(
        "va.source_documents.2025_form_cu_7.section_0002",
        "Additional Local Option Tax: The following localities have adopted an additional 1% local option sales and use tax: the City of Danville,\nCharlotte, Gloucester, Halifax, Henry, Northampton, and Patrick Counties, and effective July 1, 2023, (new locality added) Pittsylvania County.\nThe total tax rate in these localities is 6.3% (4.3% state tax, 1% local tax, and 1% additional local option tax).",
    )

    cost_dollars = field(context, "va.source_documents.2025_form_cu_7.page_1.field_20", type="whole_number")
    cost_cents = field(context, "va.source_documents.2025_form_cu_7.page_1.field_21", type="whole_number")
    if cost_dollars is None and cost_cents is None:
        return no_value(evidence=[form_cite_1, form_cite_2, line_b_cite])

    is_city_box = field(context, "va.source_documents.2025_form_cu_7.page_1.field_3", type="choice")
    is_county_box = field(context, "va.source_documents.2025_form_cu_7.page_1.field_4", type="choice")
    locality_name = field(context, "va.source_documents.2025_form_cu_7.page_1.field_5", type="text")
    if locality_name is None or locality_name == "":
        return no_value(evidence=[form_cite_1, form_cite_2, line_b_cite])

    name_has_county = "County" in locality_name or "county" in locality_name or "COUNTY" in locality_name
    name_has_city_of = "City of " in locality_name or "city of " in locality_name or "CITY OF " in locality_name
    name_has_city = "City" in locality_name or "city" in locality_name or "CITY" in locality_name
    is_city = is_city_box == "city" or (
        is_county_box != "county" and (name_has_city_of or (name_has_city and not name_has_county))
    )
    is_county = is_county_box == "county" or (is_city_box != "city" and name_has_county)

    if "Charles City" in locality_name or "charles city" in locality_name or "CHARLES CITY" in locality_name:
        lookup_key = "Charles City County"
    elif "James City" in locality_name or "james city" in locality_name or "JAMES CITY" in locality_name:
        lookup_key = "James City County"
    elif "Manassas Park" in locality_name or "manassas park" in locality_name or "MANASSAS PARK" in locality_name:
        lookup_key = "Manassas Park City"
    elif "Manassas" in locality_name or "manassas" in locality_name or "MANASSAS" in locality_name:
        lookup_key = "Manassas City"
    elif "Southampton" in locality_name or "southampton" in locality_name or "SOUTHAMPTON" in locality_name:
        lookup_key = "Southampton County"
    elif "Northampton" in locality_name or "northampton" in locality_name or "NORTHAMPTON" in locality_name:
        lookup_key = "Northampton County"
    elif (
        not is_county
        and ("Hampton" in locality_name or "hampton" in locality_name or "HAMPTON" in locality_name)
    ):
        lookup_key = "Hampton City"
    elif (
        "Charlottesville" in locality_name
        or "charlottesville" in locality_name
        or "CHARLOTTESVILLE" in locality_name
    ):
        lookup_key = "Charlottesville City"
    elif (
        not is_city
        and ("Charlotte" in locality_name or "charlotte" in locality_name or "CHARLOTTE" in locality_name)
    ):
        lookup_key = "Charlotte County"
    elif (
        not is_county
        and ("Alexandria" in locality_name or "alexandria" in locality_name or "ALEXANDRIA" in locality_name)
    ):
        lookup_key = "Alexandria City"
    elif (
        not is_city
        and ("Arlington" in locality_name or "arlington" in locality_name or "ARLINGTON" in locality_name)
    ):
        lookup_key = "Arlington County"
    elif (
        not is_county
        and ("Chesapeake" in locality_name or "chesapeake" in locality_name or "CHESAPEAKE" in locality_name)
    ):
        lookup_key = "Chesapeake City"
    elif (
        not is_city
        and ("Chesterfield" in locality_name or "chesterfield" in locality_name or "CHESTERFIELD" in locality_name)
    ):
        lookup_key = "Chesterfield County"
    elif "Fairfax" in locality_name or "fairfax" in locality_name or "FAIRFAX" in locality_name:
        lookup_key = "Fairfax City" if is_city else "Fairfax County"
    elif (
        not is_county
        and ("Falls Church" in locality_name or "falls church" in locality_name or "FALLS CHURCH" in locality_name)
    ):
        lookup_key = "Falls Church City"
    elif "Franklin" in locality_name or "franklin" in locality_name or "FRANKLIN" in locality_name:
        lookup_key = "Franklin City" if is_city else "Franklin County"
    elif (
        not is_city
        and ("Goochland" in locality_name or "goochland" in locality_name or "GOOCHLAND" in locality_name)
    ):
        lookup_key = "Goochland County"
    elif (
        not is_city
        and ("Hanover" in locality_name or "hanover" in locality_name or "HANOVER" in locality_name)
    ):
        lookup_key = "Hanover County"
    elif (
        not is_city
        and ("Henrico" in locality_name or "henrico" in locality_name or "HENRICO" in locality_name)
    ):
        lookup_key = "Henrico County"
    elif not is_city and (
        "Isle of Wight" in locality_name
        or "isle of wight" in locality_name
        or "ISLE OF WIGHT" in locality_name
        or "Isle Of Wight" in locality_name
    ):
        lookup_key = "Isle of Wight County"
    elif (
        not is_city
        and ("Loudoun" in locality_name or "loudoun" in locality_name or "LOUDOUN" in locality_name)
    ):
        lookup_key = "Loudoun County"
    elif (
        not is_city
        and ("New Kent" in locality_name or "new kent" in locality_name or "NEW KENT" in locality_name)
    ):
        lookup_key = "New Kent County"
    elif (
        not is_county
        and ("Newport News" in locality_name or "newport news" in locality_name or "NEWPORT NEWS" in locality_name)
    ):
        lookup_key = "Newport News City"
    elif (
        not is_county
        and ("Norfolk" in locality_name or "norfolk" in locality_name or "NORFOLK" in locality_name)
    ):
        lookup_key = "Norfolk City"
    elif (
        not is_county
        and ("Poquoson" in locality_name or "poquoson" in locality_name or "POQUOSON" in locality_name)
    ):
        lookup_key = "Poquoson City"
    elif (
        not is_county
        and ("Portsmouth" in locality_name or "portsmouth" in locality_name or "PORTSMOUTH" in locality_name)
    ):
        lookup_key = "Portsmouth City"
    elif (
        not is_city
        and ("Powhatan" in locality_name or "powhatan" in locality_name or "POWHATAN" in locality_name)
    ):
        lookup_key = "Powhatan County"
    elif not is_city and (
        "Prince William" in locality_name
        or "prince william" in locality_name
        or "PRINCE WILLIAM" in locality_name
    ):
        lookup_key = "Prince William County"
    elif "Richmond" in locality_name or "richmond" in locality_name or "RICHMOND" in locality_name:
        lookup_key = "Richmond City" if is_city else "Richmond County"
    elif (
        not is_county
        and ("Suffolk" in locality_name or "suffolk" in locality_name or "SUFFOLK" in locality_name)
    ):
        lookup_key = "Suffolk City"
    elif not is_county and (
        "Virginia Beach" in locality_name
        or "virginia beach" in locality_name
        or "VIRGINIA BEACH" in locality_name
    ):
        lookup_key = "Virginia Beach City"
    elif (
        not is_county
        and ("Williamsburg" in locality_name or "williamsburg" in locality_name or "WILLIAMSBURG" in locality_name)
    ):
        lookup_key = "Williamsburg City"
    elif not is_city and ("York" in locality_name or "york" in locality_name or "YORK" in locality_name):
        lookup_key = "York County"
    elif (
        not is_county
        and ("Danville" in locality_name or "danville" in locality_name or "DANVILLE" in locality_name)
    ):
        lookup_key = "Danville City"
    elif (
        not is_city
        and ("Gloucester" in locality_name or "gloucester" in locality_name or "GLOUCESTER" in locality_name)
    ):
        lookup_key = "Gloucester County"
    elif (
        not is_city
        and ("Halifax" in locality_name or "halifax" in locality_name or "HALIFAX" in locality_name)
    ):
        lookup_key = "Halifax County"
    elif not is_city and ("Henry" in locality_name or "henry" in locality_name or "HENRY" in locality_name):
        lookup_key = "Henry County"
    elif (
        not is_city
        and ("Patrick" in locality_name or "patrick" in locality_name or "PATRICK" in locality_name)
    ):
        lookup_key = "Patrick County"
    elif (
        not is_city
        and ("Pittsylvania" in locality_name or "pittsylvania" in locality_name or "PITTSYLVANIA" in locality_name)
    ):
        lookup_key = "Pittsylvania County"
    elif is_city_box == "city" and not name_has_city:
        lookup_key = locality_name + " City"
    elif is_county_box == "county" and not name_has_county:
        lookup_key = locality_name + " County"
    else:
        lookup_key = locality_name

    region = lookup(context, "va.formcu7.regions", keys=[lookup_key], type="text", column="region")

    if region is not None and (
        "Historic Triangle" in region
        or "historic triangle" in region
        or "HISTORIC TRIANGLE" in region
        or region == "historic_triangle"
    ):
        rate = 0.07
        rate_cite = historic_triangle_cite
    elif region is not None and (
        "Northern Virginia" in region
        or "northern virginia" in region
        or "NORTHERN VIRGINIA" in region
        or region == "northern_virginia"
        or "Hampton Roads" in region
        or "hampton roads" in region
        or "HAMPTON ROADS" in region
        or region == "hampton_roads"
        or "Central Virginia" in region
        or "central virginia" in region
        or "CENTRAL VIRGINIA" in region
        or region == "central_virginia"
    ):
        rate = 0.06
        rate_cite = regional_cite
    elif lookup_key in (
        "Danville City",
        "Charlotte County",
        "Gloucester County",
        "Halifax County",
        "Henry County",
        "Northampton County",
        "Patrick County",
        "Pittsylvania County",
    ):
        rate = 0.063
        rate_cite = local_option_cite
    else:
        rate = 0.053
        rate_cite = general_cite

    d = 0 if cost_dollars is None else cost_dollars
    c = 0 if cost_cents is None else cost_cents
    cost = dollars(d) + cents(c)
    cents_per_dollar = dollars(1) / cents(1)
    total_tax_cents = whole_number(round_dollars((cost * rate) * cents_per_dollar) / dollars(1))
    cents_per_dollar_int = whole_number(cents_per_dollar)
    tax_dollars = total_tax_cents // cents_per_dollar_int
    return value(tax_dollars, evidence=[form_cite_1, form_cite_2, line_b_cite, rate_cite])


@field_rule(
    target="va.source_documents.2025_form_cu_7.page_1.field_25",
    type="whole_number",
    mode="calculated",
    provides="nonfood_purchases_use_tax_cents",
)
def nonfood_purchases_use_tax_cents_cu7(context):
    form_cite_1 = embedded("2a. Non-Food Goods and Non-Personal")
    form_cite_2 = embedded("Hygiene Products Tax_")
    line_b_cite = instruction(
        "va.source_documents.2025_form_cu_7.section_0003",
        "B. Tax on Non-Food Goods and Non-Personal Hygiene Products Purchased. Multiply\n\nLine A by the applicable rate shown in the Consumer’s Use tax rates section above.\nEnter on Line 2a, Form CU-7.",
    )
    general_cite = instruction(
        "va.source_documents.2025_form_cu_7.section_0002",
        "The general tax rate for Virginia is 5.3% (4.3% state tax and 1% local tax).",
    )
    regional_cite = instruction(
        "va.source_documents.2025_form_cu_7.section_0002",
        "Central Virginia, Hampton Roads, and Northern Virginia regions: There is an additional 0.7% state tax imposed in the localities that make\nup these regions making the tax rate 6% (5% state tax and 1% local tax).",
    )
    historic_triangle_cite = instruction(
        "va.source_documents.2025_form_cu_7.section_0002",
        "Historic Triangle region: There is an additional 1.0% state tax imposed in the localities that make up Historic Triangle, making the rate in\nthis area 7% (6% state tax and 1% local tax).",
    )
    local_option_cite = instruction(
        "va.source_documents.2025_form_cu_7.section_0002",
        "Additional Local Option Tax: The following localities have adopted an additional 1% local option sales and use tax: the City of Danville,\nCharlotte, Gloucester, Halifax, Henry, Northampton, and Patrick Counties, and effective July 1, 2023, (new locality added) Pittsylvania County.\nThe total tax rate in these localities is 6.3% (4.3% state tax, 1% local tax, and 1% additional local option tax).",
    )

    cost_dollars = field(context, "va.source_documents.2025_form_cu_7.page_1.field_20", type="whole_number")
    cost_cents = field(context, "va.source_documents.2025_form_cu_7.page_1.field_21", type="whole_number")
    if cost_dollars is None and cost_cents is None:
        return no_value(evidence=[form_cite_1, form_cite_2, line_b_cite])

    is_city_box = field(context, "va.source_documents.2025_form_cu_7.page_1.field_3", type="choice")
    is_county_box = field(context, "va.source_documents.2025_form_cu_7.page_1.field_4", type="choice")
    locality_name = field(context, "va.source_documents.2025_form_cu_7.page_1.field_5", type="text")
    if locality_name is None or locality_name == "":
        return no_value(evidence=[form_cite_1, form_cite_2, line_b_cite])

    name_has_county = "County" in locality_name or "county" in locality_name or "COUNTY" in locality_name
    name_has_city_of = "City of " in locality_name or "city of " in locality_name or "CITY OF " in locality_name
    name_has_city = "City" in locality_name or "city" in locality_name or "CITY" in locality_name
    is_city = is_city_box == "city" or (
        is_county_box != "county" and (name_has_city_of or (name_has_city and not name_has_county))
    )
    is_county = is_county_box == "county" or (is_city_box != "city" and name_has_county)

    if "Charles City" in locality_name or "charles city" in locality_name or "CHARLES CITY" in locality_name:
        lookup_key = "Charles City County"
    elif "James City" in locality_name or "james city" in locality_name or "JAMES CITY" in locality_name:
        lookup_key = "James City County"
    elif "Manassas Park" in locality_name or "manassas park" in locality_name or "MANASSAS PARK" in locality_name:
        lookup_key = "Manassas Park City"
    elif "Manassas" in locality_name or "manassas" in locality_name or "MANASSAS" in locality_name:
        lookup_key = "Manassas City"
    elif "Southampton" in locality_name or "southampton" in locality_name or "SOUTHAMPTON" in locality_name:
        lookup_key = "Southampton County"
    elif "Northampton" in locality_name or "northampton" in locality_name or "NORTHAMPTON" in locality_name:
        lookup_key = "Northampton County"
    elif (
        not is_county
        and ("Hampton" in locality_name or "hampton" in locality_name or "HAMPTON" in locality_name)
    ):
        lookup_key = "Hampton City"
    elif (
        "Charlottesville" in locality_name
        or "charlottesville" in locality_name
        or "CHARLOTTESVILLE" in locality_name
    ):
        lookup_key = "Charlottesville City"
    elif (
        not is_city
        and ("Charlotte" in locality_name or "charlotte" in locality_name or "CHARLOTTE" in locality_name)
    ):
        lookup_key = "Charlotte County"
    elif (
        not is_county
        and ("Alexandria" in locality_name or "alexandria" in locality_name or "ALEXANDRIA" in locality_name)
    ):
        lookup_key = "Alexandria City"
    elif (
        not is_city
        and ("Arlington" in locality_name or "arlington" in locality_name or "ARLINGTON" in locality_name)
    ):
        lookup_key = "Arlington County"
    elif (
        not is_county
        and ("Chesapeake" in locality_name or "chesapeake" in locality_name or "CHESAPEAKE" in locality_name)
    ):
        lookup_key = "Chesapeake City"
    elif (
        not is_city
        and ("Chesterfield" in locality_name or "chesterfield" in locality_name or "CHESTERFIELD" in locality_name)
    ):
        lookup_key = "Chesterfield County"
    elif "Fairfax" in locality_name or "fairfax" in locality_name or "FAIRFAX" in locality_name:
        lookup_key = "Fairfax City" if is_city else "Fairfax County"
    elif (
        not is_county
        and ("Falls Church" in locality_name or "falls church" in locality_name or "FALLS CHURCH" in locality_name)
    ):
        lookup_key = "Falls Church City"
    elif "Franklin" in locality_name or "franklin" in locality_name or "FRANKLIN" in locality_name:
        lookup_key = "Franklin City" if is_city else "Franklin County"
    elif (
        not is_city
        and ("Goochland" in locality_name or "goochland" in locality_name or "GOOCHLAND" in locality_name)
    ):
        lookup_key = "Goochland County"
    elif (
        not is_city
        and ("Hanover" in locality_name or "hanover" in locality_name or "HANOVER" in locality_name)
    ):
        lookup_key = "Hanover County"
    elif (
        not is_city
        and ("Henrico" in locality_name or "henrico" in locality_name or "HENRICO" in locality_name)
    ):
        lookup_key = "Henrico County"
    elif not is_city and (
        "Isle of Wight" in locality_name
        or "isle of wight" in locality_name
        or "ISLE OF WIGHT" in locality_name
        or "Isle Of Wight" in locality_name
    ):
        lookup_key = "Isle of Wight County"
    elif (
        not is_city
        and ("Loudoun" in locality_name or "loudoun" in locality_name or "LOUDOUN" in locality_name)
    ):
        lookup_key = "Loudoun County"
    elif (
        not is_city
        and ("New Kent" in locality_name or "new kent" in locality_name or "NEW KENT" in locality_name)
    ):
        lookup_key = "New Kent County"
    elif (
        not is_county
        and ("Newport News" in locality_name or "newport news" in locality_name or "NEWPORT NEWS" in locality_name)
    ):
        lookup_key = "Newport News City"
    elif (
        not is_county
        and ("Norfolk" in locality_name or "norfolk" in locality_name or "NORFOLK" in locality_name)
    ):
        lookup_key = "Norfolk City"
    elif (
        not is_county
        and ("Poquoson" in locality_name or "poquoson" in locality_name or "POQUOSON" in locality_name)
    ):
        lookup_key = "Poquoson City"
    elif (
        not is_county
        and ("Portsmouth" in locality_name or "portsmouth" in locality_name or "PORTSMOUTH" in locality_name)
    ):
        lookup_key = "Portsmouth City"
    elif (
        not is_city
        and ("Powhatan" in locality_name or "powhatan" in locality_name or "POWHATAN" in locality_name)
    ):
        lookup_key = "Powhatan County"
    elif not is_city and (
        "Prince William" in locality_name
        or "prince william" in locality_name
        or "PRINCE WILLIAM" in locality_name
    ):
        lookup_key = "Prince William County"
    elif "Richmond" in locality_name or "richmond" in locality_name or "RICHMOND" in locality_name:
        lookup_key = "Richmond City" if is_city else "Richmond County"
    elif (
        not is_county
        and ("Suffolk" in locality_name or "suffolk" in locality_name or "SUFFOLK" in locality_name)
    ):
        lookup_key = "Suffolk City"
    elif not is_county and (
        "Virginia Beach" in locality_name
        or "virginia beach" in locality_name
        or "VIRGINIA BEACH" in locality_name
    ):
        lookup_key = "Virginia Beach City"
    elif (
        not is_county
        and ("Williamsburg" in locality_name or "williamsburg" in locality_name or "WILLIAMSBURG" in locality_name)
    ):
        lookup_key = "Williamsburg City"
    elif not is_city and ("York" in locality_name or "york" in locality_name or "YORK" in locality_name):
        lookup_key = "York County"
    elif (
        not is_county
        and ("Danville" in locality_name or "danville" in locality_name or "DANVILLE" in locality_name)
    ):
        lookup_key = "Danville City"
    elif (
        not is_city
        and ("Gloucester" in locality_name or "gloucester" in locality_name or "GLOUCESTER" in locality_name)
    ):
        lookup_key = "Gloucester County"
    elif (
        not is_city
        and ("Halifax" in locality_name or "halifax" in locality_name or "HALIFAX" in locality_name)
    ):
        lookup_key = "Halifax County"
    elif not is_city and ("Henry" in locality_name or "henry" in locality_name or "HENRY" in locality_name):
        lookup_key = "Henry County"
    elif (
        not is_city
        and ("Patrick" in locality_name or "patrick" in locality_name or "PATRICK" in locality_name)
    ):
        lookup_key = "Patrick County"
    elif (
        not is_city
        and ("Pittsylvania" in locality_name or "pittsylvania" in locality_name or "PITTSYLVANIA" in locality_name)
    ):
        lookup_key = "Pittsylvania County"
    elif is_city_box == "city" and not name_has_city:
        lookup_key = locality_name + " City"
    elif is_county_box == "county" and not name_has_county:
        lookup_key = locality_name + " County"
    else:
        lookup_key = locality_name

    region = lookup(context, "va.formcu7.regions", keys=[lookup_key], type="text", column="region")

    if region is not None and (
        "Historic Triangle" in region
        or "historic triangle" in region
        or "HISTORIC TRIANGLE" in region
        or region == "historic_triangle"
    ):
        rate = 0.07
        rate_cite = historic_triangle_cite
    elif region is not None and (
        "Northern Virginia" in region
        or "northern virginia" in region
        or "NORTHERN VIRGINIA" in region
        or region == "northern_virginia"
        or "Hampton Roads" in region
        or "hampton roads" in region
        or "HAMPTON ROADS" in region
        or region == "hampton_roads"
        or "Central Virginia" in region
        or "central virginia" in region
        or "CENTRAL VIRGINIA" in region
        or region == "central_virginia"
    ):
        rate = 0.06
        rate_cite = regional_cite
    elif lookup_key in (
        "Danville City",
        "Charlotte County",
        "Gloucester County",
        "Halifax County",
        "Henry County",
        "Northampton County",
        "Patrick County",
        "Pittsylvania County",
    ):
        rate = 0.063
        rate_cite = local_option_cite
    else:
        rate = 0.053
        rate_cite = general_cite

    d = 0 if cost_dollars is None else cost_dollars
    c = 0 if cost_cents is None else cost_cents
    cost = dollars(d) + cents(c)
    cents_per_dollar = dollars(1) / cents(1)
    total_tax_cents = whole_number(round_dollars((cost * rate) * cents_per_dollar) / dollars(1))
    cents_per_dollar_int = whole_number(cents_per_dollar)
    tax_cents = total_tax_cents % cents_per_dollar_int
    return value(tax_cents, evidence=[form_cite_1, form_cite_2, line_b_cite, rate_cite])


@field_rule(
    target="va.source_documents.2025_form_cu_7.page_1.field_26",
    type="whole_number",
    mode="calculated",
    provides="food_purchases_use_tax",
)
def food_purchases_use_tax_dollars_cu7(context):
    form_cite_1 = embedded("2b. Food Goods and Personal Hygiene")
    form_cite_2 = embedded("Products Tax_")
    line_d_cite = instruction(
        "va.source_documents.2025_form_cu_7.section_0003",
        "D. Tax on Food Goods and Personal Hygiene Products Purchased (Line C times .01)\nEnter on Line 2b, Form CU-7.",
    )
    food_rate_cite = instruction(
        "va.source_documents.2025_form_cu_7.section_0002",
        "Purchases of eligible food goods are subject to a reduced rate of 1.0% local tax.",
    )
    hygiene_rate_cite = instruction(
        "va.source_documents.2025_form_cu_7.section_0002",
        "Purchases of eligible personal hygiene products are subject to a reduced rate of 1.0% local tax.",
    )

    cost_dollars = field(context, "va.source_documents.2025_form_cu_7.page_1.field_22", type="whole_number")
    cost_cents = field(context, "va.source_documents.2025_form_cu_7.page_1.field_23", type="whole_number")
    if cost_dollars is None and cost_cents is None:
        return no_value(evidence=[form_cite_1, form_cite_2, line_d_cite])

    d = 0 if cost_dollars is None else cost_dollars
    c = 0 if cost_cents is None else cost_cents
    cost = dollars(d) + cents(c)
    cents_per_dollar = dollars(1) / cents(1)
    total_tax_cents = whole_number(round_dollars((cost * 0.01) * cents_per_dollar) / dollars(1))
    cents_per_dollar_int = whole_number(cents_per_dollar)
    tax_dollars = total_tax_cents // cents_per_dollar_int
    return value(
        tax_dollars,
        evidence=[form_cite_1, form_cite_2, line_d_cite, food_rate_cite, hygiene_rate_cite],
    )


@field_rule(
    target="va.source_documents.2025_form_cu_7.page_1.field_27",
    type="whole_number",
    mode="calculated",
    provides="food_purchases_use_tax_cents",
)
def food_purchases_use_tax_cents_cu7(context):
    form_cite_1 = embedded("2b. Food Goods and Personal Hygiene")
    form_cite_2 = embedded("Products Tax_")
    line_d_cite = instruction(
        "va.source_documents.2025_form_cu_7.section_0003",
        "D. Tax on Food Goods and Personal Hygiene Products Purchased (Line C times .01)\nEnter on Line 2b, Form CU-7.",
    )
    food_rate_cite = instruction(
        "va.source_documents.2025_form_cu_7.section_0002",
        "Purchases of eligible food goods are subject to a reduced rate of 1.0% local tax.",
    )
    hygiene_rate_cite = instruction(
        "va.source_documents.2025_form_cu_7.section_0002",
        "Purchases of eligible personal hygiene products are subject to a reduced rate of 1.0% local tax.",
    )

    cost_dollars = field(context, "va.source_documents.2025_form_cu_7.page_1.field_22", type="whole_number")
    cost_cents = field(context, "va.source_documents.2025_form_cu_7.page_1.field_23", type="whole_number")
    if cost_dollars is None and cost_cents is None:
        return no_value(evidence=[form_cite_1, form_cite_2, line_d_cite])

    d = 0 if cost_dollars is None else cost_dollars
    c = 0 if cost_cents is None else cost_cents
    cost = dollars(d) + cents(c)
    cents_per_dollar = dollars(1) / cents(1)
    total_tax_cents = whole_number(round_dollars((cost * 0.01) * cents_per_dollar) / dollars(1))
    cents_per_dollar_int = whole_number(cents_per_dollar)
    tax_cents = total_tax_cents % cents_per_dollar_int
    return value(
        tax_cents,
        evidence=[form_cite_1, form_cite_2, line_d_cite, food_rate_cite, hygiene_rate_cite],
    )

@field_rule(
    target="va.source_documents.2025_form_cu_7.page_1.field_28",
    type="whole_number",
    mode="calculated",
    provides="total_use_tax",
)
def total_use_tax_dollars_cu7(context):
    form_cite_1 = embedded("3. Total Tax Dollar")
    form_cite_2 = embedded("Total Tax (Add lines 2a and 2b)")

    tax_2a_dollars = field(
        context,
        "va.source_documents.2025_form_cu_7.page_1.field_24",
        type="whole_number",
        blank="zero",
    )
    tax_2a_cents = field(
        context,
        "va.source_documents.2025_form_cu_7.page_1.field_25",
        type="whole_number",
        blank="zero",
    )
    tax_2b_dollars = field(
        context,
        "va.source_documents.2025_form_cu_7.page_1.field_26",
        type="whole_number",
        blank="zero",
    )
    tax_2b_cents = field(
        context,
        "va.source_documents.2025_form_cu_7.page_1.field_27",
        type="whole_number",
        blank="zero",
    )

    total_tax = (
        dollars(tax_2a_dollars)
        + cents(tax_2a_cents)
        + dollars(tax_2b_dollars)
        + cents(tax_2b_cents)
    )
    cents_per_dollar = dollars(1) / cents(1)
    total_tax_cents = whole_number(round_dollars(total_tax * cents_per_dollar) / dollars(1))
    cents_per_dollar_int = whole_number(cents_per_dollar)
    tax_dollars = whole_number(total_tax_cents // cents_per_dollar_int)
    return value(tax_dollars, evidence=[form_cite_1, form_cite_2])


@field_rule(
    target="va.source_documents.2025_form_cu_7.page_1.field_29",
    type="whole_number",
    mode="calculated",
    provides="total_use_tax.cents",
)
def total_use_tax_cents_cu7(context):
    form_cite_1 = embedded("3. Total Tax Cents")
    form_cite_2 = embedded("Total Tax (Add lines 2a and 2b)")

    tax_2a_dollars = field(
        context,
        "va.source_documents.2025_form_cu_7.page_1.field_24",
        type="whole_number",
        blank="zero",
    )
    tax_2a_cents = field(
        context,
        "va.source_documents.2025_form_cu_7.page_1.field_25",
        type="whole_number",
        blank="zero",
    )
    tax_2b_dollars = field(
        context,
        "va.source_documents.2025_form_cu_7.page_1.field_26",
        type="whole_number",
        blank="zero",
    )
    tax_2b_cents = field(
        context,
        "va.source_documents.2025_form_cu_7.page_1.field_27",
        type="whole_number",
        blank="zero",
    )

    total_tax = (
        dollars(tax_2a_dollars)
        + cents(tax_2a_cents)
        + dollars(tax_2b_dollars)
        + cents(tax_2b_cents)
    )
    cents_per_dollar = dollars(1) / cents(1)
    total_tax_cents = whole_number(round_dollars(total_tax * cents_per_dollar) / dollars(1))
    cents_per_dollar_int = whole_number(cents_per_dollar)
    tax_cents = whole_number(total_tax_cents % cents_per_dollar_int)
    return value(tax_cents, evidence=[form_cite_1, form_cite_2])


@field_rule(
    target="va.source_documents.2025_form_cu_7.page_1.field_30",
    type="whole_number",
    mode="calculated",
    provides="penalty_amount",
)
def penalty_amount_dollars_cu7(context):
    form_cite_1 = embedded("4. Penalty Dollar")
    form_cite_2 = embedded("4. Penalty (See Instructions)")
    penalty_cite = embedded(
        "Line 4. Penalty: No penalty is due if this return is filed with payment\n\n"
        "by the due date. If a return is not filed or the tax is not paid\n"
        "by the due date, the penalty is 6% of the amount on line 3 for\n"
        "each month or fraction of a month that the payment is late.\n"
        "The minimum penalty is $10. The maximum penalty is 30%\n"
        "of the amount on Line 3."
    )

    line_3_dollars = field(
        context,
        "va.source_documents.2025_form_cu_7.page_1.field_28",
        type="whole_number",
        blank="zero",
    )
    line_3_cents = field(
        context,
        "va.source_documents.2025_form_cu_7.page_1.field_29",
        type="whole_number",
        blank="zero",
    )
    line_3 = dollars(line_3_dollars) + cents(line_3_cents)
    if line_3 <= dollars(0):
        return value(whole_number(0), evidence=[form_cite_1, form_cite_2, penalty_cite])

    months_late = fact(
        context,
        "consumer_use_tax_months_late",
        type="whole_number",
        label="Number of months (or fraction of a month) the return or payment is late",
        description="Enter 0 if filed and paid by the due date; otherwise enter the number of months or fraction of a month late.",
    )
    if months_late is None or months_late <= 0:
        return value(whole_number(0), evidence=[form_cite_1, form_cite_2, penalty_cite])

    penalty = max(min(line_3 * 0.06 * months_late, line_3 * 0.30), dollars(10))
    cents_per_dollar = dollars(1) / cents(1)
    total_penalty_cents = whole_number(round_dollars(penalty * cents_per_dollar) / dollars(1))
    cents_per_dollar_int = whole_number(cents_per_dollar)
    penalty_dollars = whole_number(total_penalty_cents // cents_per_dollar_int)
    return value(penalty_dollars, evidence=[form_cite_1, form_cite_2, penalty_cite])


@field_rule(
    target="va.source_documents.2025_form_cu_7.page_1.field_31",
    type="whole_number",
    mode="calculated",
    provides="penalty_amount.cents",
)
def penalty_amount_cents_cu7(context):
    form_cite_1 = embedded("4. Penalty Cents")
    form_cite_2 = embedded("4. Penalty (See Instructions)")
    penalty_cite = embedded(
        "Line 4. Penalty: No penalty is due if this return is filed with payment\n\n"
        "by the due date. If a return is not filed or the tax is not paid\n"
        "by the due date, the penalty is 6% of the amount on line 3 for\n"
        "each month or fraction of a month that the payment is late.\n"
        "The minimum penalty is $10. The maximum penalty is 30%\n"
        "of the amount on Line 3."
    )

    line_3_dollars = field(
        context,
        "va.source_documents.2025_form_cu_7.page_1.field_28",
        type="whole_number",
        blank="zero",
    )
    line_3_cents = field(
        context,
        "va.source_documents.2025_form_cu_7.page_1.field_29",
        type="whole_number",
        blank="zero",
    )
    line_3 = dollars(line_3_dollars) + cents(line_3_cents)
    if line_3 <= dollars(0):
        return value(whole_number(0), evidence=[form_cite_1, form_cite_2, penalty_cite])

    months_late = fact(
        context,
        "consumer_use_tax_months_late",
        type="whole_number",
        label="Number of months (or fraction of a month) the return or payment is late",
        description="Enter 0 if filed and paid by the due date; otherwise enter the number of months or fraction of a month late.",
    )
    if months_late is None or months_late <= 0:
        return value(whole_number(0), evidence=[form_cite_1, form_cite_2, penalty_cite])

    penalty = max(min(line_3 * 0.06 * months_late, line_3 * 0.30), dollars(10))
    cents_per_dollar = dollars(1) / cents(1)
    total_penalty_cents = whole_number(round_dollars(penalty * cents_per_dollar) / dollars(1))
    cents_per_dollar_int = whole_number(cents_per_dollar)
    penalty_cents = whole_number(total_penalty_cents % cents_per_dollar_int)
    return value(penalty_cents, evidence=[form_cite_1, form_cite_2, penalty_cite])

@field_rule(
    target="va.source_documents.2025_form_cu_7.page_1.field_32",
    type="whole_number",
    mode="user_entry",
)
def interest_amount_dollars_cu7(context):
    form_cite_1 = embedded("5. Interest Dollar")
    form_cite_2 = embedded("Interest (See Instructions)")
    interest_cite = embedded(
        "Line 5. Interest: No interest is due if payment is made by the due date.\n\n"
        "If payment is made after the due date, interest is computed on\n"
        "the tax due on Line 3 at the rate established in Section 6621\n"
        "of the Internal Revenue Code, plus 2%. The correct interest\n"
        "rate can be accessed on the website at www.tax.virginia.gov."
    )

    line_3_dollars = field(
        context,
        "va.source_documents.2025_form_cu_7.page_1.field_28",
        type="whole_number",
        blank="zero",
    )
    line_3_cents = field(
        context,
        "va.source_documents.2025_form_cu_7.page_1.field_29",
        type="whole_number",
        blank="zero",
    )
    line_3 = dollars(line_3_dollars) + cents(line_3_cents)
    if line_3 <= dollars(0):
        return value(whole_number(0), evidence=[form_cite_1, form_cite_2, interest_cite])

    months_late = fact(
        context,
        "consumer_use_tax_months_late",
        type="whole_number",
        label="Number of months (or fraction of a month) the return or payment is late",
        description="Enter 0 if filed and paid by the due date; otherwise enter the number of months or fraction of a month late.",
    )
    if months_late is None or months_late <= 0:
        return value(whole_number(0), evidence=[form_cite_1, form_cite_2, interest_cite])

    interest_dollars = fact(
        context,
        "interest_amount.dollars",
        type="whole_number",
        label="5. Interest (See Instructions) - Dollars",
        description="Whole-dollar portion of interest due on Line 3 tax paid after the due date.",
    )
    return value(interest_dollars, evidence=[form_cite_1, form_cite_2, interest_cite])


@field_rule(
    target="va.source_documents.2025_form_cu_7.page_1.field_33",
    type="whole_number",
    mode="user_entry",
)
def interest_amount_cents_cu7(context):
    form_cite_1 = embedded("5. Interest Cents")
    form_cite_2 = embedded("Interest (See Instructions)")
    interest_cite = embedded(
        "Line 5. Interest: No interest is due if payment is made by the due date.\n\n"
        "If payment is made after the due date, interest is computed on\n"
        "the tax due on Line 3 at the rate established in Section 6621\n"
        "of the Internal Revenue Code, plus 2%. The correct interest\n"
        "rate can be accessed on the website at www.tax.virginia.gov."
    )

    line_3_dollars = field(
        context,
        "va.source_documents.2025_form_cu_7.page_1.field_28",
        type="whole_number",
        blank="zero",
    )
    line_3_cents = field(
        context,
        "va.source_documents.2025_form_cu_7.page_1.field_29",
        type="whole_number",
        blank="zero",
    )
    line_3 = dollars(line_3_dollars) + cents(line_3_cents)
    if line_3 <= dollars(0):
        return value(whole_number(0), evidence=[form_cite_1, form_cite_2, interest_cite])

    months_late = fact(
        context,
        "consumer_use_tax_months_late",
        type="whole_number",
        label="Number of months (or fraction of a month) the return or payment is late",
        description="Enter 0 if filed and paid by the due date; otherwise enter the number of months or fraction of a month late.",
    )
    if months_late is None or months_late <= 0:
        return value(whole_number(0), evidence=[form_cite_1, form_cite_2, interest_cite])

    interest_cents = fact(
        context,
        "interest_amount.cents",
        type="whole_number",
        label="5. Interest (See Instructions) - Cents",
        description="Cents portion (0 to 99) of interest due on Line 3 tax paid after the due date.",
    )
    return value(interest_cents, evidence=[form_cite_1, form_cite_2, interest_cite])


@field_rule(
    target="va.source_documents.2025_form_cu_7.page_1.field_34",
    type="whole_number",
    mode="calculated",
    provides="total_due",
)
def total_due_dollars_cu7(context):
    form_cite_1 = embedded("6. Total Due Dollar")
    form_cite_2 = embedded("6. Total Due (Add Lines 3, 4 & 5)")
    line_6_cite = embedded("Line 6. Total Due: Add Lines 3, 4 and 5 and enter the total.")

    line_3_dollars = field(
        context,
        "va.source_documents.2025_form_cu_7.page_1.field_28",
        type="whole_number",
        blank="zero",
    )
    line_3_cents = field(
        context,
        "va.source_documents.2025_form_cu_7.page_1.field_29",
        type="whole_number",
        blank="zero",
    )
    line_4_dollars = field(
        context,
        "va.source_documents.2025_form_cu_7.page_1.field_30",
        type="whole_number",
        blank="zero",
    )
    line_4_cents = field(
        context,
        "va.source_documents.2025_form_cu_7.page_1.field_31",
        type="whole_number",
        blank="zero",
    )
    line_5_dollars = field(
        context,
        "va.source_documents.2025_form_cu_7.page_1.field_32",
        type="whole_number",
        blank="zero",
    )
    line_5_cents = field(
        context,
        "va.source_documents.2025_form_cu_7.page_1.field_33",
        type="whole_number",
        blank="zero",
    )

    line_3 = dollars(line_3_dollars) + cents(line_3_cents)
    line_4 = dollars(line_4_dollars) + cents(line_4_cents)
    line_5 = dollars(line_5_dollars) + cents(line_5_cents)
    total = line_3 + line_4 + line_5

    cents_per_dollar = dollars(1) / cents(1)
    total_cents = whole_number(round_dollars(total * cents_per_dollar) / dollars(1))
    cents_per_dollar_int = whole_number(cents_per_dollar)
    total_dollars = whole_number(total_cents // cents_per_dollar_int)
    return value(total_dollars, evidence=[form_cite_1, form_cite_2, line_6_cite])


@field_rule(
    target="va.source_documents.2025_form_cu_7.page_1.field_35",
    type="whole_number",
    mode="calculated",
    provides="total_due.cents",
)
def total_due_cents_cu7(context):
    form_cite_1 = embedded("6. Total Due (Add Lines 3, 4 & 5)")
    line_6_cite = embedded("Line 6. Total Due: Add Lines 3, 4 and 5 and enter the total.")

    line_3_dollars = field(
        context,
        "va.source_documents.2025_form_cu_7.page_1.field_28",
        type="whole_number",
        blank="zero",
    )
    line_3_cents = field(
        context,
        "va.source_documents.2025_form_cu_7.page_1.field_29",
        type="whole_number",
        blank="zero",
    )
    line_4_dollars = field(
        context,
        "va.source_documents.2025_form_cu_7.page_1.field_30",
        type="whole_number",
        blank="zero",
    )
    line_4_cents = field(
        context,
        "va.source_documents.2025_form_cu_7.page_1.field_31",
        type="whole_number",
        blank="zero",
    )
    line_5_dollars = field(
        context,
        "va.source_documents.2025_form_cu_7.page_1.field_32",
        type="whole_number",
        blank="zero",
    )
    line_5_cents = field(
        context,
        "va.source_documents.2025_form_cu_7.page_1.field_33",
        type="whole_number",
        blank="zero",
    )

    line_3 = dollars(line_3_dollars) + cents(line_3_cents)
    line_4 = dollars(line_4_dollars) + cents(line_4_cents)
    line_5 = dollars(line_5_dollars) + cents(line_5_cents)
    total = line_3 + line_4 + line_5

    cents_per_dollar = dollars(1) / cents(1)
    total_cents = whole_number(round_dollars(total * cents_per_dollar) / dollars(1))
    cents_per_dollar_int = whole_number(cents_per_dollar)
    total_cents_remainder = whole_number(total_cents % cents_per_dollar_int)
    return value(total_cents_remainder, evidence=[form_cite_1, line_6_cite])
