import QtQuick
import QtQuick.Layouts
import RinUI

FluentWindow {
    id: win
    visible: true
    width: 1280
    height: 820
    title: "ClassIsland Guardian"
    color: "#202020"

    navigationView.visible: false

    Loader {
        width: parent.width
        height: parent.height
        source: cigBase + "/pages/app_settings.qml"
    }
}
