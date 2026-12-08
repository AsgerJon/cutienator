//  Written by dev_tooling.RitualGenerator from the records of QtWebEngineQui
//  ck/6.12.0/QtWebEngineQuick/private/ui_delegates_manager_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtWebEngineQuick/private/qtwebenginequickglobal_p.h>
#include <QtWebEngineQuick/QtWebEngineQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtWebEngineQuick/private/ui_delegates_manager_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtCore/qpoint.h>
#include <cstring>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtWebEngineQuick/private/ui_delegates_manager_p.h>
#include <QtCore/qdiriterator.h>
#include <QtCore/qfileinfo.h>
#include <QtCore/qlist.h>
#include <QtCore/qtimer.h>
#include <QtGui/qcursor.h>
#include <QtGui/qguiapplication.h>
#include <QtGui/qscreen.h>
#include <QtQml/qqmlcontext.h>
#include <QtQml/qqmlengine.h>
#include <QtQml/qqmlproperty.h>
#include <QtQuick/qquickwindow.h>
#include <algorithm>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

using namespace Qt::Literals::StringLiterals;

//  from ../qtwebengine/src/webenginequick/ui_delegates_manager.cpp, line 781, as _ZN15QtWebEngineCore18UIDelegatesManager8showMenuEP7QObject
namespace QtWebEngineCore {
using namespace Qt::Literals::StringLiterals;
inline void UIDelegatesManager::showMenu(QObject *menu)
{
    QMetaObject::invokeMethod(menu, "open");
}
}  // namespace QtWebEngineCore
//  -----------------------------------------------------------------------

//  A QtWebEngineCore::UIDelegatesManager that Python can take functions over in. Every QtWebEngineCore::UIDelegatesManager
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQtWebEngineCore_UIDelegatesManagerCall0)(const void *, QQuickWebEngineAction *, QObject *, bool, bool, int *);
typedef void * (*CuteQtWebEngineCore_UIDelegatesManagerCall1)(const void *, QObject *, const QString *, const QPoint *, int *);
typedef void (*CuteQtWebEngineCore_UIDelegatesManagerCall2)(const void *, QObject *, int *);
class CuteQtWebEngineCore_UIDelegatesManager : public QtWebEngineCore::UIDelegatesManager {
public:
  using QtWebEngineCore::UIDelegatesManager::UIDelegatesManager;
  void *taken[3] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN15QtWebEngineCore18UIDelegatesManager11addMenuItemEP21QQuickWebEngineActionP7QObjectbb")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN15QtWebEngineCore18UIDelegatesManager7addMenuEP7QObjectRK7QStringRK6QPoint")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN15QtWebEngineCore18UIDelegatesManager8showMenuEP7QObject")) {
      taken[2] = call;
      return true;
    }
    return false;
  }

  //  void QtWebEngineCore::UIDelegatesManager::addMenuItem(QQuickWebEngine
  //      Action *action, QObject *menu, bool checkable, bool checked)
  void addMenuItem(
      QQuickWebEngineAction *action,
      QObject *menu,
      bool checkable,
      bool checked) override {
    if (taken[0]) {
      int handled = 0;
      CuteQtWebEngineCore_UIDelegatesManagerCall0 call = reinterpret_cast<CuteQtWebEngineCore_UIDelegatesManagerCall0>(taken[0]);
      call(this, action, menu, checkable, checked, &handled);
      if (handled) return;
    }
    QtWebEngineCore::UIDelegatesManager::addMenuItem(action, menu, checkable, checked);
  }

  //  QObject *QtWebEngineCore::UIDelegatesManager::addMenu(QObject
  //      *parentMenu, const QString &title, const QPoint &pos)
  QObject *addMenu(
      QObject *parentMenu,
      const QString &title,
      const QPoint &pos) override {
    if (taken[1]) {
      int handled = 0;
      CuteQtWebEngineCore_UIDelegatesManagerCall1 call = reinterpret_cast<CuteQtWebEngineCore_UIDelegatesManagerCall1>(taken[1]);
      void * given = call(this, parentMenu, &title, &pos, &handled);
      if (handled) return static_cast<QObject *>(given);
    }
    return QtWebEngineCore::UIDelegatesManager::addMenu(parentMenu, title, pos);
  }

  //  void QtWebEngineCore::UIDelegatesManager::showMenu(QObject *menu)
  void showMenu(QObject *menu) override {
    if (taken[2]) {
      int handled = 0;
      CuteQtWebEngineCore_UIDelegatesManagerCall2 call = reinterpret_cast<CuteQtWebEngineCore_UIDelegatesManagerCall2>(taken[2]);
      call(this, menu, &handled);
      if (handled) return;
    }
    QtWebEngineCore::UIDelegatesManager::showMenu(menu);
  }
};

//  QString QtWebEngineCore::UIDelegatesManager::tr(const char *sourceText,
//      const char *disambiguation, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN15QtWebEngineCore18UIDelegatesManager2trEPKcS2_i(
    const char *sourceText,
    const char *disambiguation,
    int n) {
  return new QString(
      QtWebEngineCore::UIDelegatesManager::tr(
          sourceText,
          disambiguation,
          n));
}

//  QtWebEngineCore::UIDelegatesManager::~UIDelegatesManager()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QtWebEngineCore18UIDelegatesManagerD1Ev(
    QtWebEngineCore::UIDelegatesManager *self) {
  delete self;
}

//  void
//      QtWebEngineCore::UIDelegatesManager::addMenuItem(QQuickWebEngineActio
//      n *action, QObject *menu, bool checkable, bool checked)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QtWebEngineCore18UIDelegatesManager11addMenuItemEP21QQuickWebEngineActionP7QObjectbb(
    QtWebEngineCore::UIDelegatesManager *self,
    QQuickWebEngineAction *action,
    QObject *menu,
    bool checkable,
    bool checked) {
  self->addMenuItem(action, menu, checkable, checked);
}

//  QObject *QtWebEngineCore::UIDelegatesManager::addMenu(QObject
//      *parentMenu, const QString &title, const QPoint &pos)
extern "C" Q_DECL_EXPORT
QObject *ritual_ZN15QtWebEngineCore18UIDelegatesManager7addMenuEP7QObjectRK7QStringRK6QPoint(
    QtWebEngineCore::UIDelegatesManager *self,
    QObject *parentMenu,
    const QString *title,
    const QPoint *pos) {
  return self->addMenu(parentMenu, *title, *pos);
}

//  void QtWebEngineCore::UIDelegatesManager::showMenu(QObject *menu)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QtWebEngineCore18UIDelegatesManager8showMenuEP7QObject(
    QtWebEngineCore::UIDelegatesManager *self,
    QObject *menu) {
  self->showMenu(menu);
}

//  a Python function taken by a CuteQtWebEngineCore_UIDelegatesManager, for
//      the function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QtWebEngineCore_UIDelegatesManager(
    QtWebEngineCore::UIDelegatesManager *self,
    const char *key,
    void *call) {
  return static_cast<CuteQtWebEngineCore_UIDelegatesManager *>(self)->take(key, call);
}

//  void QtWebEngineCore::UIDelegatesManager::showMenu(QObject *menu)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN15QtWebEngineCore18UIDelegatesManager8showMenuEP7QObject(
    QtWebEngineCore::UIDelegatesManager *self,
    QObject *menu) {
  self->QtWebEngineCore::UIDelegatesManager::showMenu(menu);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member QQuickWebEngineView *
//      QtWebEngineCore::UIDelegatesManager::m_view
extern "C" Q_DECL_EXPORT
QQuickWebEngineView *ritual_get_15QtWebEngineCore18UIDelegatesManager6m_view(
    QtWebEngineCore::UIDelegatesManager *self) {
  return self->m_view;
}

//  writes the data member QQuickWebEngineView *
//      QtWebEngineCore::UIDelegatesManager::m_view
extern "C" Q_DECL_EXPORT
void ritual_set_15QtWebEngineCore18UIDelegatesManager6m_view(
    QtWebEngineCore::UIDelegatesManager *self,
    QQuickWebEngineView *value) {
  self->m_view = value;
}

//  reads the data member QStringList
//      QtWebEngineCore::UIDelegatesManager::m_moduleList
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_get_15QtWebEngineCore18UIDelegatesManager12m_moduleList(
    QtWebEngineCore::UIDelegatesManager *self) {
  return &self->m_moduleList;
}

//  writes the data member QStringList
//      QtWebEngineCore::UIDelegatesManager::m_moduleList
extern "C" Q_DECL_EXPORT
void ritual_set_15QtWebEngineCore18UIDelegatesManager12m_moduleList(
    QtWebEngineCore::UIDelegatesManager *self,
    const QList<QString> *value) {
  self->m_moduleList = *value;
}

//  reads the data member QQmlComponent *
//      QtWebEngineCore::UIDelegatesManager::menuComponent
extern "C" Q_DECL_EXPORT
QQmlComponent *ritual_get_15QtWebEngineCore18UIDelegatesManager13menuComponent(
    QtWebEngineCore::UIDelegatesManager *self) {
  return self->menuComponent;
}

//  writes the data member QQmlComponent *
//      QtWebEngineCore::UIDelegatesManager::menuComponent
extern "C" Q_DECL_EXPORT
void ritual_set_15QtWebEngineCore18UIDelegatesManager13menuComponent(
    QtWebEngineCore::UIDelegatesManager *self,
    QQmlComponent *value) {
  self->menuComponent = value;
}

//  reads the data member QQmlComponent *
//      QtWebEngineCore::UIDelegatesManager::menuItemComponent
extern "C" Q_DECL_EXPORT
QQmlComponent *ritual_get_15QtWebEngineCore18UIDelegatesManager17menuItemComponent(
    QtWebEngineCore::UIDelegatesManager *self) {
  return self->menuItemComponent;
}

//  writes the data member QQmlComponent *
//      QtWebEngineCore::UIDelegatesManager::menuItemComponent
extern "C" Q_DECL_EXPORT
void ritual_set_15QtWebEngineCore18UIDelegatesManager17menuItemComponent(
    QtWebEngineCore::UIDelegatesManager *self,
    QQmlComponent *value) {
  self->menuItemComponent = value;
}

//  reads the data member QQmlComponent *
//      QtWebEngineCore::UIDelegatesManager::menuSeparatorComponent
extern "C" Q_DECL_EXPORT
QQmlComponent *ritual_get_15QtWebEngineCore18UIDelegatesManager22menuSeparatorComponent(
    QtWebEngineCore::UIDelegatesManager *self) {
  return self->menuSeparatorComponent;
}

//  writes the data member QQmlComponent *
//      QtWebEngineCore::UIDelegatesManager::menuSeparatorComponent
extern "C" Q_DECL_EXPORT
void ritual_set_15QtWebEngineCore18UIDelegatesManager22menuSeparatorComponent(
    QtWebEngineCore::UIDelegatesManager *self,
    QQmlComponent *value) {
  self->menuSeparatorComponent = value;
}

//  reads the data member QQmlComponent *
//      QtWebEngineCore::UIDelegatesManager::alertDialogComponent
extern "C" Q_DECL_EXPORT
QQmlComponent *ritual_get_15QtWebEngineCore18UIDelegatesManager20alertDialogComponent(
    QtWebEngineCore::UIDelegatesManager *self) {
  return self->alertDialogComponent;
}

//  writes the data member QQmlComponent *
//      QtWebEngineCore::UIDelegatesManager::alertDialogComponent
extern "C" Q_DECL_EXPORT
void ritual_set_15QtWebEngineCore18UIDelegatesManager20alertDialogComponent(
    QtWebEngineCore::UIDelegatesManager *self,
    QQmlComponent *value) {
  self->alertDialogComponent = value;
}

//  reads the data member QQmlComponent *
//      QtWebEngineCore::UIDelegatesManager::colorDialogComponent
extern "C" Q_DECL_EXPORT
QQmlComponent *ritual_get_15QtWebEngineCore18UIDelegatesManager20colorDialogComponent(
    QtWebEngineCore::UIDelegatesManager *self) {
  return self->colorDialogComponent;
}

//  writes the data member QQmlComponent *
//      QtWebEngineCore::UIDelegatesManager::colorDialogComponent
extern "C" Q_DECL_EXPORT
void ritual_set_15QtWebEngineCore18UIDelegatesManager20colorDialogComponent(
    QtWebEngineCore::UIDelegatesManager *self,
    QQmlComponent *value) {
  self->colorDialogComponent = value;
}

//  reads the data member QQmlComponent *
//      QtWebEngineCore::UIDelegatesManager::confirmDialogComponent
extern "C" Q_DECL_EXPORT
QQmlComponent *ritual_get_15QtWebEngineCore18UIDelegatesManager22confirmDialogComponent(
    QtWebEngineCore::UIDelegatesManager *self) {
  return self->confirmDialogComponent;
}

//  writes the data member QQmlComponent *
//      QtWebEngineCore::UIDelegatesManager::confirmDialogComponent
extern "C" Q_DECL_EXPORT
void ritual_set_15QtWebEngineCore18UIDelegatesManager22confirmDialogComponent(
    QtWebEngineCore::UIDelegatesManager *self,
    QQmlComponent *value) {
  self->confirmDialogComponent = value;
}

//  reads the data member QQmlComponent *
//      QtWebEngineCore::UIDelegatesManager::promptDialogComponent
extern "C" Q_DECL_EXPORT
QQmlComponent *ritual_get_15QtWebEngineCore18UIDelegatesManager21promptDialogComponent(
    QtWebEngineCore::UIDelegatesManager *self) {
  return self->promptDialogComponent;
}

//  writes the data member QQmlComponent *
//      QtWebEngineCore::UIDelegatesManager::promptDialogComponent
extern "C" Q_DECL_EXPORT
void ritual_set_15QtWebEngineCore18UIDelegatesManager21promptDialogComponent(
    QtWebEngineCore::UIDelegatesManager *self,
    QQmlComponent *value) {
  self->promptDialogComponent = value;
}

//  reads the data member QQmlComponent *
//      QtWebEngineCore::UIDelegatesManager::filePickerComponent
extern "C" Q_DECL_EXPORT
QQmlComponent *ritual_get_15QtWebEngineCore18UIDelegatesManager19filePickerComponent(
    QtWebEngineCore::UIDelegatesManager *self) {
  return self->filePickerComponent;
}

//  writes the data member QQmlComponent *
//      QtWebEngineCore::UIDelegatesManager::filePickerComponent
extern "C" Q_DECL_EXPORT
void ritual_set_15QtWebEngineCore18UIDelegatesManager19filePickerComponent(
    QtWebEngineCore::UIDelegatesManager *self,
    QQmlComponent *value) {
  self->filePickerComponent = value;
}

//  reads the data member QQmlComponent *
//      QtWebEngineCore::UIDelegatesManager::directoryPickerComponent
extern "C" Q_DECL_EXPORT
QQmlComponent *ritual_get_15QtWebEngineCore18UIDelegatesManager24directoryPickerComponent(
    QtWebEngineCore::UIDelegatesManager *self) {
  return self->directoryPickerComponent;
}

//  writes the data member QQmlComponent *
//      QtWebEngineCore::UIDelegatesManager::directoryPickerComponent
extern "C" Q_DECL_EXPORT
void ritual_set_15QtWebEngineCore18UIDelegatesManager24directoryPickerComponent(
    QtWebEngineCore::UIDelegatesManager *self,
    QQmlComponent *value) {
  self->directoryPickerComponent = value;
}

//  reads the data member QQmlComponent *
//      QtWebEngineCore::UIDelegatesManager::authenticationDialogComponent
extern "C" Q_DECL_EXPORT
QQmlComponent *ritual_get_15QtWebEngineCore18UIDelegatesManager29authenticationDialogComponent(
    QtWebEngineCore::UIDelegatesManager *self) {
  return self->authenticationDialogComponent;
}

//  writes the data member QQmlComponent *
//      QtWebEngineCore::UIDelegatesManager::authenticationDialogComponent
extern "C" Q_DECL_EXPORT
void ritual_set_15QtWebEngineCore18UIDelegatesManager29authenticationDialogComponent(
    QtWebEngineCore::UIDelegatesManager *self,
    QQmlComponent *value) {
  self->authenticationDialogComponent = value;
}

//  reads the data member QQmlComponent *
//      QtWebEngineCore::UIDelegatesManager::toolTipComponent
extern "C" Q_DECL_EXPORT
QQmlComponent *ritual_get_15QtWebEngineCore18UIDelegatesManager16toolTipComponent(
    QtWebEngineCore::UIDelegatesManager *self) {
  return self->toolTipComponent;
}

//  writes the data member QQmlComponent *
//      QtWebEngineCore::UIDelegatesManager::toolTipComponent
extern "C" Q_DECL_EXPORT
void ritual_set_15QtWebEngineCore18UIDelegatesManager16toolTipComponent(
    QtWebEngineCore::UIDelegatesManager *self,
    QQmlComponent *value) {
  self->toolTipComponent = value;
}

//  reads the data member QQmlComponent *
//      QtWebEngineCore::UIDelegatesManager::touchHandleComponent
extern "C" Q_DECL_EXPORT
QQmlComponent *ritual_get_15QtWebEngineCore18UIDelegatesManager20touchHandleComponent(
    QtWebEngineCore::UIDelegatesManager *self) {
  return self->touchHandleComponent;
}

//  writes the data member QQmlComponent *
//      QtWebEngineCore::UIDelegatesManager::touchHandleComponent
extern "C" Q_DECL_EXPORT
void ritual_set_15QtWebEngineCore18UIDelegatesManager20touchHandleComponent(
    QtWebEngineCore::UIDelegatesManager *self,
    QQmlComponent *value) {
  self->touchHandleComponent = value;
}

//  reads the data member QQmlComponent *
//      QtWebEngineCore::UIDelegatesManager::touchSelectionMenuComponent
extern "C" Q_DECL_EXPORT
QQmlComponent *ritual_get_15QtWebEngineCore18UIDelegatesManager27touchSelectionMenuComponent(
    QtWebEngineCore::UIDelegatesManager *self) {
  return self->touchSelectionMenuComponent;
}

//  writes the data member QQmlComponent *
//      QtWebEngineCore::UIDelegatesManager::touchSelectionMenuComponent
extern "C" Q_DECL_EXPORT
void ritual_set_15QtWebEngineCore18UIDelegatesManager27touchSelectionMenuComponent(
    QtWebEngineCore::UIDelegatesManager *self,
    QQmlComponent *value) {
  self->touchSelectionMenuComponent = value;
}

//  reads the data member QQmlComponent *
//      QtWebEngineCore::UIDelegatesManager::autofillPopupComponent
extern "C" Q_DECL_EXPORT
QQmlComponent *ritual_get_15QtWebEngineCore18UIDelegatesManager22autofillPopupComponent(
    QtWebEngineCore::UIDelegatesManager *self) {
  return self->autofillPopupComponent;
}

//  writes the data member QQmlComponent *
//      QtWebEngineCore::UIDelegatesManager::autofillPopupComponent
extern "C" Q_DECL_EXPORT
void ritual_set_15QtWebEngineCore18UIDelegatesManager22autofillPopupComponent(
    QtWebEngineCore::UIDelegatesManager *self,
    QQmlComponent *value) {
  self->autofillPopupComponent = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QtWebEngineCore::UIDelegatesManager, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QtWebEngineCore_UIDelegatesManager() {
  return new QMetaType(QMetaType::fromType<QtWebEngineCore::UIDelegatesManager>());
}
