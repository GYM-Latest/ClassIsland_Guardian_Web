import QtQuick
import QtQuick.Layouts
import RinUI

FluentWindow {
    id: win
    visible: true
    width: 1280
    height: 820
    title: "ClassIsland Guardian"
    color: "#1b1b1b"

    navigationView.visible: false

    Loader {
        width: parent.width
        height: parent.height
        source: cigBase + pagePath
    }
}
