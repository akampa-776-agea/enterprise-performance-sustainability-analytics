class BusinessClassification:
    """
    Classifies business activities into primary, secondary
    and tertiary economic sectors.
    """

    SECTOR_MAPPING = {
        # Primary sector
        "crop farming": "Primary",
        "livestock farming": "Primary",
        "livestock trading": "Primary",
        "poultry farming": "Primary",
        "fishing": "Primary",

        # Secondary sector
        "food processing": "Secondary",
        "tailoring": "Secondary",
        "carpentry": "Secondary",
        "metal fabrication": "Secondary",
        "construction": "Secondary",

        # Tertiary sector
        "retail": "Tertiary",
        "wholesale": "Tertiary",
        "mobile money": "Tertiary",
        "food vending": "Tertiary",
        "transport": "Tertiary",
        "salon": "Tertiary",
        "restaurant": "Tertiary",
        "other services": "Tertiary"
    }

    @classmethod
    def classify_business(cls, business_type: str) -> str:
        """
        Return the economic sector for a given business type.
        """

        if not business_type or not business_type.strip():
            raise ValueError("Business type cannot be empty.")

        business_type = business_type.strip().lower()

        if business_type not in cls.SECTOR_MAPPING:
            return "Unclassified"

        return cls.SECTOR_MAPPING[business_type]

    @classmethod
    def get_available_business_types(cls) -> list[str]:
        """Return all supported business types."""

        return list(cls.SECTOR_MAPPING.keys())