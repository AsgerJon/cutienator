//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuickControls2/6.12.0/QtQuickControls2/private/qquickstyleplugin_p.h,
//  Qt 6.12.0. Changes made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtQuickControls2/QtQuickControls2>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuickControls2/private/qquickstyleplugin_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuickControls2/qquickstyle.h>
#include <QtQuickControls2/private/qquickstyle_p.h>
#include <QtQuickControls2/private/qquickstyleplugin_p.h>
#include <QtCore/private/qfileselector_p.h>
#include <QtCore/qloggingcategory.h>
#include <QtGui/qstylehints.h>
#include <QtGui/qguiapplication.h>
#include <QtQml/qqmlengine.h>
#include <QtQml/qqmlfile.h>
#include <QtQml/private/qqmlmetatype_p.h>
#include <QtQuickTemplates2/private/qquicktheme_p_p.h>
#include <QtCore/qtyperevision.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qtdeclarative/src/quickcontrols/qquickstyleplugin.cpp, line 22, as local:qquickstyleplugin.cpp:QQuickThemeChangeObserver
Q_STATIC_LOGGING_CATEGORY(lcStylePlugin, "qt.quick.controls.styleplugin")

class QQuickThemeChangeObserver : public QObject {
    Q_OBJECT
public:
    explicit QQuickThemeChangeObserver()
    {
        QStyleHints *styleHints = QGuiApplication::styleHints();
        moveToThread(styleHints->thread());
        styleHints->installEventFilter(this);
    }

Q_SIGNALS:
    void paletteOrThemeChanged();

protected:
    bool eventFilter(QObject *object, QEvent *event) override {
        Q_UNUSED(object);
        if (event->type() == QEvent::ApplicationPaletteChange || event->type() == QEvent::ThemeChange)
            emit paletteOrThemeChanged();
        return false;
    }
};

//  from ../qtdeclarative/src/quickcontrols/qquickstyleplugin.cpp, line 47, as _ZN17QQuickStylePlugin15ObserverDeleterclEP25QQuickThemeChangeObserver
inline void QQuickStylePlugin::ObserverDeleter::operator()(QQuickThemeChangeObserver *observer)
{
    observer->disconnect();
    observer->deleteLater();
}
//  -----------------------------------------------------------------------

//  void
//      QQuickStylePlugin::ObserverDeleter::operator()(QQuickThemeChangeObser
//      ver *observer)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QQuickStylePlugin15ObserverDeleterclEP25QQuickThemeChangeObserver(
    QQuickStylePlugin::ObserverDeleter *self,
    QQuickThemeChangeObserver *observer) {
  self->operator()(observer);
}

//  QQuickStylePlugin::ObserverDeleter::ObserverDeleter()
extern "C" Q_DECL_EXPORT
QQuickStylePlugin::ObserverDeleter *ritual_ZN17QQuickStylePlugin15ObserverDeleterC1Ev() {
  return new QQuickStylePlugin::ObserverDeleter();
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QQuickStylePlugin::ObserverDeleter::~ObserverDeleter()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QQuickStylePlugin15ObserverDeleterD1Ev(
    QQuickStylePlugin::ObserverDeleter *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQuickStylePlugin::ObserverDeleter, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQuickStylePlugin_ObserverDeleter() {
  return new QMetaType(QMetaType::fromType<QQuickStylePlugin::ObserverDeleter>());
}
