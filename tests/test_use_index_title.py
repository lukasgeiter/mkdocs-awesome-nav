def test_disabled_by_default(mkdocs):
    """Test that index.md title is not used when the feature is disabled (default)."""
    mkdocs.docs(
        """
        user-guide/
            index.md
            | ---
            | title: User Guide Documentation
            | ---
            | # User Guide
            another-page.md
        """
    )
    mkdocs.build().assert_nav(
        """
        - User guide:
            - User Guide Documentation: user-guide/index.md
            - Another page: user-guide/another-page.md
        """
    )


def test_enabled_via_local_config(mkdocs):
    """Test that index.md title is used when enabled via local .nav.yml configuration."""
    mkdocs.docs(
        """
        user-guide/
            index.md
            | ---
            | title: User Guide Documentation
            | ---
            | # User Guide
            another-page.md
            .nav.yml
            | use_index_title: true
        """
    )
    mkdocs.build().assert_nav(
        """
        - User Guide Documentation:
            - User Guide Documentation: user-guide/index.md
            - Another page: user-guide/another-page.md
        """
    )


def test_sort_sections_by_numeric_index_title(mkdocs):
    mkdocs.docs(
        """
        latest/
            index.md
            | ---
            | title: 2026
            | ---
        previous/
            README.md
            | ---
            | title: 0
            | ---
        .nav.yml
        | use_index_title: true
        | sort:
        |   by: title
        |   type: alphabetical
        |   ignore_case: true
        """
    )
    mkdocs.build().assert_nav(
        """
        - "0":
            - 0: previous/README.md
        - "2026":
            - 2026: latest/index.md
        """
    )


def test_explicit_title_override(mkdocs):
    """Test that explicitly set title overrides index.md title."""
    mkdocs.docs(
        """
        user-guide/
            index.md
            | ---
            | title: User Guide Documentation
            | ---
            | # User Guide
            another-page.md
            .nav.yml
            | title: Custom Title
            | use_index_title: true
        """
    )
    mkdocs.build().assert_nav(
        """
        - Custom Title:
            - User Guide Documentation: user-guide/index.md
            - Another page: user-guide/another-page.md
        """
    )


def test_external_override(mkdocs):
    """Test that externally specified title overrides index.md title."""
    mkdocs.docs(
        """
        user-guide/
            index.md
            | ---
            | title: User Guide Documentation
            | ---
            | # User Guide
            another-page.md
            .nav.yml
            | use_index_title: true
        .nav.yml
        | nav:
        |   - External Title: user-guide
        """
    )
    mkdocs.build().assert_nav(
        """
        - External Title:
            - User Guide Documentation: user-guide/index.md
            - Another page: user-guide/another-page.md
        """
    )


def test_no_metadata(mkdocs):
    """Test fallback to directory name when index.md has no title metadata."""
    mkdocs.docs(
        """
        user-guide/
            index.md
            | # User Guide
            | 
            | This is content without frontmatter title.
            another-page.md
            .nav.yml
            | use_index_title: true
        """
    )
    mkdocs.build().assert_nav(
        """
        - User guide:
            - User Guide: user-guide/index.md
            - Another page: user-guide/another-page.md
        """
    )


def test_inheritance(mkdocs):
    """Test that use_index_title setting is inherited from parent configs."""
    mkdocs.docs(
        """
        user-guide/
            basics/
                index.md
                | ---
                | title: Basic Concepts
                | ---
                | # Basics
                getting-started.md
            index.md
            | ---
            | title: User Guide Documentation
            | ---
            | # User Guide
            .nav.yml
            | use_index_title: true
        """
    )
    mkdocs.build().assert_nav(
        """
        - User Guide Documentation:
            - User Guide Documentation: user-guide/index.md
            - Basic Concepts:
                - Basic Concepts: user-guide/basics/index.md
                - Getting started: user-guide/basics/getting-started.md
        """
    )


def test_local_override_inheritance(mkdocs):
    """Test that local config can override inherited use_index_title setting."""
    mkdocs.docs(
        """
        user-guide/
            basics/
                index.md
                | ---
                | title: Basic Concepts
                | ---
                | # Basics
                getting-started.md
                .nav.yml
                | use_index_title: false
            index.md
            | ---
            | title: User Guide Documentation
            | ---
            | # User Guide
            .nav.yml
            | use_index_title: true
        """
    )
    mkdocs.build().assert_nav(
        """
        - User Guide Documentation:
            - User Guide Documentation: user-guide/index.md
            - Basics:
                - Basic Concepts: user-guide/basics/index.md
                - Getting started: user-guide/basics/getting-started.md
        """
    )


def test_with_preserve_directory_names(mkdocs):
    """Test interaction with preserve_directory_names setting."""
    mkdocs.docs(
        """
        user-guide/
            index.md
            | ---
            | title: User Guide Documentation
            | ---
            | # User Guide
            another-page.md
            .nav.yml
            | use_index_title: true
            | preserve_directory_names: true
        """
    )
    mkdocs.build().assert_nav(
        """
        - user-guide:
            - User Guide Documentation: user-guide/index.md
            - Another page: user-guide/another-page.md
        """
    )


def test_readme(mkdocs):
    """Test that README.md title is used when enabled and no index.md exists."""
    mkdocs.docs(
        """
        user-guide/
            README.md
            | ---
            | title: User Guide Documentation
            | ---
            | # User Guide
            another-page.md
            .nav.yml
            | use_index_title: true
        """
    )
    mkdocs.build().assert_nav(
        """
        - User Guide Documentation:
            - User Guide Documentation: user-guide/README.md
            - Another page: user-guide/another-page.md
        """
    )


def test_readme_disabled_by_default(mkdocs):
    """Test that README.md title is not used when the feature is disabled (default)."""
    mkdocs.docs(
        """
        user-guide/
            README.md
            | ---
            | title: User Guide Documentation
            | ---
            | # User Guide
            another-page.md
        """
    )
    mkdocs.build().assert_nav(
        """
        - User guide:
            - User Guide Documentation: user-guide/README.md
            - Another page: user-guide/another-page.md
        """
    )


def test_readme_no_metadata(mkdocs):
    """Test fallback to directory name when README.md has no title metadata."""
    mkdocs.docs(
        """
        user-guide/
            README.md
            | # User Guide
            |
            | This is content without frontmatter title.
            another-page.md
            .nav.yml
            | use_index_title: true
        """
    )
    mkdocs.build().assert_nav(
        """
        - User guide:
            - User Guide: user-guide/README.md
            - Another page: user-guide/another-page.md
        """
    )


def test_readme_and_index_precedence(mkdocs):
    """Test that index.md takes precedence over README.md when both exist."""
    mkdocs.docs(
        """
        user-guide/
            index.md
            | ---
            | title: Index Title
            | ---
            | # Index
            README.md
            | ---
            | title: README Title
            | ---
            | # README
            another-page.md
            .nav.yml
            | use_index_title: true
        """
    )
    mkdocs.build().assert_nav(
        """
        - Index Title:
            - Index Title: user-guide/index.md
            - Another page: user-guide/another-page.md
        """
    )


def test_readme_and_index_without_metadata(mkdocs):
    """Test that index.md without metadata takes precedence over README.md with title."""
    mkdocs.docs(
        """
        user-guide/
            index.md
            | # Index
            README.md
            | ---
            | title: README Title
            | ---
            | # README
            another-page.md
            .nav.yml
            | use_index_title: true
        """
    )
    mkdocs.build().assert_nav(
        """
        - User guide:
            - Index: user-guide/index.md
            - Another page: user-guide/another-page.md
        """
    )


def test_no_index_or_readme(mkdocs):
    """Test fallback to directory name when neither index.md nor README.md exists."""
    mkdocs.docs(
        """
        user-guide/
            another-page.md
            .nav.yml
            | use_index_title: true
        """
    )
    mkdocs.build().assert_nav(
        """
        - User guide:
            - Another page: user-guide/another-page.md
        """
    )
