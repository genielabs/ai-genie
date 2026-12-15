# Composing YoT dashboards

A standalone game dashboard fills its assigned container, including a bounded chat or editor preview. Use 100% width and height and measure the stage inside it. Avoid browser viewport sizing and page scrolling during play. Regular dashboards can scroll. Embedded game cards keep their assigned dimensions.

See widgets.composition for the shared widget contract. In YoT bundled frontend libraries resolve against the frontend base. Where available, refresh:active and refresh:inactive signal host activation; combine them with document visibility and viewport intersection. Confirm placement in the selected YoT dashboard separately from saving the widget.
