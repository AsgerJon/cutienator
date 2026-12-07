//  Written by dev_tooling.RitualGenerator from the records of
//  QtWidgets/6.12.0/QtWidgets/private/qaccessiblemenu_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtGui/qtguiglobal.h>
#include <QtWidgets/qtwidgetsglobal.h>
#include <QtWidgets/private/qtwidgetsglobal_p.h>
#if QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
#if QT_CONFIG(menu)
#include <QtWidgets/private/qtwidgetsglobal_p.h>
#include <QtWidgets/QtWidgets>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtWidgets/private/qaccessiblemenu_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qrect.h>
#include <QtCore/qstring.h>
#include <QtGui/qaccessible.h>
#include <QtGui/qcolor.h>
#include <QtCore/qlist.h>
#include <cstring>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtWidgets/private/qaccessiblemenu_p.h>
#if QT_CONFIG(menu)
#include <QtWidgets/qmenu.h>
#endif
#if QT_CONFIG(menubar)
#include <QtWidgets/qmenubar.h>
#endif
#include <QtWidgets/qstyle.h>
#include <QtWidgets/private/qwidget_p.h>
#if QT_CONFIG(accessibility)
#include <QtGui/private/qaccessiblehelper_p.h>
#endif
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from src/widgets/accessible/qaccessiblemenu.cpp, line 203, as _ZN19QAccessibleMenuItem14interface_castEN11QAccessible13InterfaceTypeE
#if QT_CONFIG(accessibility)
#if QT_CONFIG(menu)
inline void *QAccessibleMenuItem::interface_cast(QAccessible::InterfaceType t)
{
    if (t == QAccessible::ActionInterface)
        return static_cast<QAccessibleActionInterface*>(this);
    return nullptr;
}
#endif  // QT_CONFIG(menu)
#endif  // QT_CONFIG(accessibility)

//  from src/widgets/accessible/qaccessiblemenu.cpp, line 247, as _ZN19QAccessibleMenuItem7setTextEN11QAccessible4TextERK7QString
#if QT_CONFIG(accessibility)
#if QT_CONFIG(menu)
inline void QAccessibleMenuItem::setText(QAccessible::Text /*t*/, const QString & /*text */)
{
}
#endif  // QT_CONFIG(menu)
#endif  // QT_CONFIG(accessibility)

//  from src/widgets/accessible/qaccessiblemenu.cpp, line 320, as _ZN19QAccessibleMenuItem8doActionERK7QString
#if QT_CONFIG(accessibility)
#if QT_CONFIG(menu)
inline void QAccessibleMenuItem::doAction(const QString &actionName)
{
    if (!m_action->isEnabled())
        return;

    if (actionName == pressAction()) {
        m_action->trigger();
    } else if (actionName == showMenuAction()) {
#if QT_CONFIG(menubar)
        if (QMenuBar *bar = qobject_cast<QMenuBar*>(owner())) {
            if (m_action->menu() && m_action->menu()->isVisible()) {
                m_action->menu()->hide();
            } else {
                bar->setActiveAction(m_action);
            }
        } else
#endif
          if (QMenu *menu = qobject_cast<QMenu*>(owner())){
            if (m_action->menu() && m_action->menu()->isVisible()) {
                m_action->menu()->hide();
            } else {
                menu->setActiveAction(m_action);
            }
        }
    }
}
#endif  // QT_CONFIG(menu)
#endif  // QT_CONFIG(accessibility)

//  from src/widgets/accessible/qaccessiblemenu.cpp, line 174, as _ZNK19QAccessibleMenuItem10childCountEv
#if QT_CONFIG(accessibility)
#if QT_CONFIG(menu)
inline int QAccessibleMenuItem::childCount() const
{
    return m_action->menu() ? 1 : 0;
}
#endif  // QT_CONFIG(menu)
#endif  // QT_CONFIG(accessibility)

//  from src/widgets/accessible/qaccessiblemenu.cpp, line 306, as _ZNK19QAccessibleMenuItem11actionNamesEv
#if QT_CONFIG(accessibility)
#if QT_CONFIG(menu)
inline QStringList QAccessibleMenuItem::actionNames() const
{
    QStringList actions;
    if (!m_action || m_action->isSeparator())
        return actions;

    if (m_action->menu()) {
        actions << showMenuAction();
    } else {
        actions << pressAction();
    }
    return actions;
}
#endif  // QT_CONFIG(menu)
#endif  // QT_CONFIG(accessibility)

//  from src/widgets/accessible/qaccessiblemenu.cpp, line 179, as _ZNK19QAccessibleMenuItem12indexOfChildEPK20QAccessibleInterface
#if QT_CONFIG(accessibility)
#if QT_CONFIG(menu)
inline int QAccessibleMenuItem::indexOfChild(const QAccessibleInterface * child) const
{
    if (child && child->role() == QAccessible::PopupMenu && child->object() == m_action->menu())
        return 0;
    return -1;
}
#endif  // QT_CONFIG(menu)
#endif  // QT_CONFIG(accessibility)

//  from src/widgets/accessible/qaccessiblemenu.cpp, line 347, as _ZNK19QAccessibleMenuItem20keyBindingsForActionERK7QString
#if QT_CONFIG(accessibility)
#if QT_CONFIG(menu)
inline QStringList QAccessibleMenuItem::keyBindingsForAction(const QString &) const
{
    return QStringList();
}
#endif  // QT_CONFIG(menu)
#endif  // QT_CONFIG(accessibility)

//  from src/widgets/accessible/qaccessiblemenu.cpp, line 223, as _ZNK19QAccessibleMenuItem4rectEv
#if QT_CONFIG(accessibility)
#if QT_CONFIG(menu)
inline QRect QAccessibleMenuItem::rect() const
{
    QRect rect;
    QWidget *own = owner();
#if QT_CONFIG(menubar)
    if (QMenuBar *menuBar = qobject_cast<QMenuBar*>(own)) {
        rect = menuBar->actionGeometry(m_action);
        QPoint globalPos = menuBar->mapToGlobal(QPoint(0,0));
        rect = rect.translated(globalPos);
    } else
#endif // QT_CONFIG(menubar)
    if (QMenu *menu = qobject_cast<QMenu*>(own)) {
        rect = menu->actionGeometry(m_action);
        QPoint globalPos = menu->mapToGlobal(QPoint(0,0));
        rect = rect.translated(globalPos);
    }
    return rect;
}
#endif  // QT_CONFIG(menu)
#endif  // QT_CONFIG(accessibility)

//  from src/widgets/accessible/qaccessiblemenu.cpp, line 242, as _ZNK19QAccessibleMenuItem4roleEv
#if QT_CONFIG(accessibility)
#if QT_CONFIG(menu)
inline QAccessible::Role QAccessibleMenuItem::role() const
{
    return m_action->isSeparator() ? QAccessible::Separator : QAccessible::MenuItem;
}
#endif  // QT_CONFIG(menu)
#endif  // QT_CONFIG(accessibility)

//  from src/widgets/accessible/qaccessiblemenu.cpp, line 196, as _ZNK19QAccessibleMenuItem5childEi
#if QT_CONFIG(accessibility)
#if QT_CONFIG(menu)
inline QAccessibleInterface *QAccessibleMenuItem::child(int index) const
{
    if (index == 0 && action()->menu())
        return QAccessible::queryAccessibleInterface(action()->menu());
    return nullptr;
}
#endif  // QT_CONFIG(menu)
#endif  // QT_CONFIG(accessibility)

//  from src/widgets/accessible/qaccessiblemenu.cpp, line 251, as _ZNK19QAccessibleMenuItem5stateEv
#if QT_CONFIG(accessibility)
#if QT_CONFIG(menu)
inline QAccessible::State QAccessibleMenuItem::state() const
{
    QAccessible::State s;
    QWidget *own = owner();

    if (own && (own->testAttribute(Qt::WA_WState_Visible) == false || m_action->isVisible() == false)) {
        s.invisible = true;
    }

    if (QMenu *menu = qobject_cast<QMenu*>(own)) {
        if (menu->activeAction() == m_action)
            s.focused = true;
#if QT_CONFIG(menubar)
    } else if (QMenuBar *menuBar = qobject_cast<QMenuBar*>(own)) {
        if (menuBar->activeAction() == m_action)
            s.focused = true;
#endif
    }
    if (own && own->style()->styleHint(QStyle::SH_Menu_MouseTracking, nullptr, own))
        s.hotTracked = true;
    if (m_action->isSeparator() || !m_action->isEnabled())
        s.disabled = true;
    if (m_action->isChecked())
        s.checked = true;
    if (m_action->isCheckable())
        s.checkable = true;

    return s;
}
#endif  // QT_CONFIG(menu)
#endif  // QT_CONFIG(accessibility)

//  from src/widgets/accessible/qaccessiblemenu.cpp, line 210, as _ZNK19QAccessibleMenuItem6objectEv
#if QT_CONFIG(accessibility)
#if QT_CONFIG(menu)
inline QObject *QAccessibleMenuItem::object() const
{
    return m_action;
}
#endif  // QT_CONFIG(menu)
#endif  // QT_CONFIG(accessibility)

//  from src/widgets/accessible/qaccessiblemenu.cpp, line 191, as _ZNK19QAccessibleMenuItem6parentEv
#if QT_CONFIG(accessibility)
#if QT_CONFIG(menu)
inline QAccessibleInterface *QAccessibleMenuItem::parent() const
{
    return QAccessible::queryAccessibleInterface(owner());
}
#endif  // QT_CONFIG(menu)
#endif  // QT_CONFIG(accessibility)

//  from src/widgets/accessible/qaccessiblemenu.cpp, line 216, as _ZNK19QAccessibleMenuItem6windowEv
#if QT_CONFIG(accessibility)
#if QT_CONFIG(menu)
inline QWindow *QAccessibleMenuItem::window() const
{
    return m_owner.isNull()
        ? nullptr
        : qt_widget_private(m_owner.data())->windowHandle(QWidgetPrivate::WindowHandleMode::Closest);
}
#endif  // QT_CONFIG(menu)
#endif  // QT_CONFIG(accessibility)

//  from src/widgets/accessible/qaccessiblemenu.cpp, line 163, as _ZNK19QAccessibleMenuItem7childAtEii
#if QT_CONFIG(accessibility)
#if QT_CONFIG(menu)
inline QAccessibleInterface *QAccessibleMenuItem::childAt(int x, int y ) const
{
    for (int i = childCount() - 1; i >= 0; --i) {
        QAccessibleInterface *childInterface = child(i);
        if (childInterface->rect().contains(x,y)) {
            return childInterface;
        }
    }
    return nullptr;
}
#endif  // QT_CONFIG(menu)
#endif  // QT_CONFIG(accessibility)

//  from src/widgets/accessible/qaccessiblemenu.cpp, line 186, as _ZNK19QAccessibleMenuItem7isValidEv
#if QT_CONFIG(accessibility)
#if QT_CONFIG(menu)
inline bool QAccessibleMenuItem::isValid() const
{
    return m_action && m_owner;
}
#endif  // QT_CONFIG(menu)
#endif  // QT_CONFIG(accessibility)

//  from src/widgets/accessible/qaccessiblemenu.cpp, line 160, as _ZN19QAccessibleMenuItemD1Ev
#if QT_CONFIG(accessibility)
#if QT_CONFIG(menu)
inline QAccessibleMenuItem::~QAccessibleMenuItem()
{}
#endif  // QT_CONFIG(menu)
#endif  // QT_CONFIG(accessibility)

//  from src/widgets/accessible/qaccessiblemenu.cpp, line 358, as _ZNK19QAccessibleMenuItem5ownerEv
#if QT_CONFIG(accessibility)
#if QT_CONFIG(menu)
inline QWidget *QAccessibleMenuItem::owner() const
{
    return m_owner;
}
#endif  // QT_CONFIG(menu)
#endif  // QT_CONFIG(accessibility)

//  from src/widgets/accessible/qaccessiblemenu.cpp, line 353, as _ZNK19QAccessibleMenuItem6actionEv
#if QT_CONFIG(accessibility)
#if QT_CONFIG(menu)
inline QAction *QAccessibleMenuItem::action() const
{
    return m_action;
}
#endif  // QT_CONFIG(menu)
#endif  // QT_CONFIG(accessibility)
//  -----------------------------------------------------------------------

//  A QAccessibleMenuItem that Python can take functions over in. Every QAccessibleMenuItem
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if QT_CONFIG(accessibility)
#if QT_CONFIG(menu)
typedef void * (*CuteQAccessibleMenuItemCall0)(const void *, int, int *);
#endif  // QT_CONFIG(menu)
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
#if QT_CONFIG(menu)
typedef int (*CuteQAccessibleMenuItemCall1)(const void *, int *);
#endif  // QT_CONFIG(menu)
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
#if QT_CONFIG(menu)
typedef void * (*CuteQAccessibleMenuItemCall2)(const void *, int, int, int *);
#endif  // QT_CONFIG(menu)
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
#if QT_CONFIG(menu)
typedef bool (*CuteQAccessibleMenuItemCall3)(const void *, int *);
#endif  // QT_CONFIG(menu)
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
#if QT_CONFIG(menu)
typedef int (*CuteQAccessibleMenuItemCall4)(const void *, const QAccessibleInterface *, int *);
#endif  // QT_CONFIG(menu)
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
#if QT_CONFIG(menu)
typedef void * (*CuteQAccessibleMenuItemCall5)(const void *, int *);
#endif  // QT_CONFIG(menu)
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
#if QT_CONFIG(menu)
typedef void * (*CuteQAccessibleMenuItemCall6)(const void *, int, int *);
#endif  // QT_CONFIG(menu)
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
#if QT_CONFIG(menu)
typedef void * (*CuteQAccessibleMenuItemCall7)(const void *, int *);
#endif  // QT_CONFIG(menu)
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
#if QT_CONFIG(menu)
typedef void * (*CuteQAccessibleMenuItemCall8)(const void *, int *);
#endif  // QT_CONFIG(menu)
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
#if QT_CONFIG(menu)
typedef const QRect * (*CuteQAccessibleMenuItemCall9)(const void *, int *);
#endif  // QT_CONFIG(menu)
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
#if QT_CONFIG(menu)
typedef int (*CuteQAccessibleMenuItemCall10)(const void *, int *);
#endif  // QT_CONFIG(menu)
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
#if QT_CONFIG(menu)
typedef void (*CuteQAccessibleMenuItemCall11)(const void *, int, const QString *, int *);
#endif  // QT_CONFIG(menu)
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
#if QT_CONFIG(menu)
typedef const QAccessible::State * (*CuteQAccessibleMenuItemCall12)(const void *, int *);
#endif  // QT_CONFIG(menu)
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
#if QT_CONFIG(menu)
typedef QString * (*CuteQAccessibleMenuItemCall13)(const void *, int, int *);
#endif  // QT_CONFIG(menu)
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
#if QT_CONFIG(menu)
typedef const QList<QString> * (*CuteQAccessibleMenuItemCall14)(const void *, int *);
#endif  // QT_CONFIG(menu)
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
#if QT_CONFIG(menu)
typedef void (*CuteQAccessibleMenuItemCall15)(const void *, const QString *, int *);
#endif  // QT_CONFIG(menu)
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
#if QT_CONFIG(menu)
typedef const QList<QString> * (*CuteQAccessibleMenuItemCall16)(const void *, const QString *, int *);
#endif  // QT_CONFIG(menu)
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef void * (*CuteQAccessibleMenuItemCall17)(const void *, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef const QColor * (*CuteQAccessibleMenuItemCall18)(const void *, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef const QColor * (*CuteQAccessibleMenuItemCall19)(const void *, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef void (*CuteQAccessibleMenuItemCall20)(const void *, int, void *, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef QString * (*CuteQAccessibleMenuItemCall21)(const void *, const QString *, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef QString * (*CuteQAccessibleMenuItemCall22)(const void *, const QString *, int *);
#endif  // QT_CONFIG(accessibility)
class CuteQAccessibleMenuItem : public QAccessibleMenuItem {
public:
  using QAccessibleMenuItem::QAccessibleMenuItem;
  void *taken[23] = {};

  bool take(const char *key, void *call) {
#if QT_CONFIG(accessibility)
#if QT_CONFIG(menu)
    if (!std::strcmp(key, "_ZN20QAccessibleInterface14interface_castEN11QAccessible13InterfaceTypeE")) {
      taken[0] = call;
      return true;
    }
#endif  // QT_CONFIG(menu)
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
#if QT_CONFIG(menu)
    if (!std::strcmp(key, "_ZNK20QAccessibleInterface10childCountEv")) {
      taken[1] = call;
      return true;
    }
#endif  // QT_CONFIG(menu)
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
#if QT_CONFIG(menu)
    if (!std::strcmp(key, "_ZNK20QAccessibleInterface7childAtEii")) {
      taken[2] = call;
      return true;
    }
#endif  // QT_CONFIG(menu)
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
#if QT_CONFIG(menu)
    if (!std::strcmp(key, "_ZNK20QAccessibleInterface7isValidEv")) {
      taken[3] = call;
      return true;
    }
#endif  // QT_CONFIG(menu)
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
#if QT_CONFIG(menu)
    if (!std::strcmp(key, "_ZNK20QAccessibleInterface12indexOfChildEPKS_")) {
      taken[4] = call;
      return true;
    }
#endif  // QT_CONFIG(menu)
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
#if QT_CONFIG(menu)
    if (!std::strcmp(key, "_ZNK20QAccessibleInterface6parentEv")) {
      taken[5] = call;
      return true;
    }
#endif  // QT_CONFIG(menu)
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
#if QT_CONFIG(menu)
    if (!std::strcmp(key, "_ZNK20QAccessibleInterface5childEi")) {
      taken[6] = call;
      return true;
    }
#endif  // QT_CONFIG(menu)
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
#if QT_CONFIG(menu)
    if (!std::strcmp(key, "_ZNK20QAccessibleInterface6objectEv")) {
      taken[7] = call;
      return true;
    }
#endif  // QT_CONFIG(menu)
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
#if QT_CONFIG(menu)
    if (!std::strcmp(key, "_ZNK20QAccessibleInterface6windowEv")) {
      taken[8] = call;
      return true;
    }
#endif  // QT_CONFIG(menu)
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
#if QT_CONFIG(menu)
    if (!std::strcmp(key, "_ZNK20QAccessibleInterface4rectEv")) {
      taken[9] = call;
      return true;
    }
#endif  // QT_CONFIG(menu)
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
#if QT_CONFIG(menu)
    if (!std::strcmp(key, "_ZNK20QAccessibleInterface4roleEv")) {
      taken[10] = call;
      return true;
    }
#endif  // QT_CONFIG(menu)
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
#if QT_CONFIG(menu)
    if (!std::strcmp(key, "_ZN20QAccessibleInterface7setTextEN11QAccessible4TextERK7QString")) {
      taken[11] = call;
      return true;
    }
#endif  // QT_CONFIG(menu)
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
#if QT_CONFIG(menu)
    if (!std::strcmp(key, "_ZNK20QAccessibleInterface5stateEv")) {
      taken[12] = call;
      return true;
    }
#endif  // QT_CONFIG(menu)
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
#if QT_CONFIG(menu)
    if (!std::strcmp(key, "_ZNK20QAccessibleInterface4textEN11QAccessible4TextE")) {
      taken[13] = call;
      return true;
    }
#endif  // QT_CONFIG(menu)
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
#if QT_CONFIG(menu)
    if (!std::strcmp(key, "_ZNK26QAccessibleActionInterface11actionNamesEv")) {
      taken[14] = call;
      return true;
    }
#endif  // QT_CONFIG(menu)
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
#if QT_CONFIG(menu)
    if (!std::strcmp(key, "_ZN26QAccessibleActionInterface8doActionERK7QString")) {
      taken[15] = call;
      return true;
    }
#endif  // QT_CONFIG(menu)
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
#if QT_CONFIG(menu)
    if (!std::strcmp(key, "_ZNK26QAccessibleActionInterface20keyBindingsForActionERK7QString")) {
      taken[16] = call;
      return true;
    }
#endif  // QT_CONFIG(menu)
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZNK20QAccessibleInterface10focusChildEv")) {
      taken[17] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZNK20QAccessibleInterface15foregroundColorEv")) {
      taken[18] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZNK20QAccessibleInterface15backgroundColorEv")) {
      taken[19] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZN20QAccessibleInterface12virtual_hookEiPv")) {
      taken[20] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZNK26QAccessibleActionInterface19localizedActionNameERK7QString")) {
      taken[21] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZNK26QAccessibleActionInterface26localizedActionDescriptionERK7QString")) {
      taken[22] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
    return false;
  }

#if QT_CONFIG(accessibility)
#if QT_CONFIG(menu)
  //  void *QAccessibleMenuItem::interface_cast(QAccessible::InterfaceType
  //      t)
  void *interface_cast(QAccessible::InterfaceType t) override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQAccessibleMenuItemCall0 cuteCall = reinterpret_cast<CuteQAccessibleMenuItemCall0>(taken[0]);
      void * cuteGiven = cuteCall(this, static_cast<int>(t), &cuteHandled);
      if (cuteHandled) return static_cast<void *>(cuteGiven);
    }
    return QAccessibleMenuItem::interface_cast(t);
  }
#endif  // QT_CONFIG(menu)
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
#if QT_CONFIG(menu)
  //  int QAccessibleMenuItem::childCount() const
  int childCount() const override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQAccessibleMenuItemCall1 cuteCall = reinterpret_cast<CuteQAccessibleMenuItemCall1>(taken[1]);
      int cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QAccessibleMenuItem::childCount();
  }
#endif  // QT_CONFIG(menu)
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
#if QT_CONFIG(menu)
  //  QAccessibleInterface *QAccessibleMenuItem::childAt(int x, int y)
  //      const
  QAccessibleInterface *childAt(int x, int y) const override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQAccessibleMenuItemCall2 cuteCall = reinterpret_cast<CuteQAccessibleMenuItemCall2>(taken[2]);
      void * cuteGiven = cuteCall(this, x, y, &cuteHandled);
      if (cuteHandled) return static_cast<QAccessibleInterface *>(cuteGiven);
    }
    return QAccessibleMenuItem::childAt(x, y);
  }
#endif  // QT_CONFIG(menu)
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
#if QT_CONFIG(menu)
  //  bool QAccessibleMenuItem::isValid() const
  bool isValid() const override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQAccessibleMenuItemCall3 cuteCall = reinterpret_cast<CuteQAccessibleMenuItemCall3>(taken[3]);
      bool cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QAccessibleMenuItem::isValid();
  }
#endif  // QT_CONFIG(menu)
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
#if QT_CONFIG(menu)
  //  int QAccessibleMenuItem::indexOfChild(const QAccessibleInterface
  //      *child) const
  int indexOfChild(const QAccessibleInterface *child) const override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteQAccessibleMenuItemCall4 cuteCall = reinterpret_cast<CuteQAccessibleMenuItemCall4>(taken[4]);
      int cuteGiven = cuteCall(this, child, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QAccessibleMenuItem::indexOfChild(child);
  }
#endif  // QT_CONFIG(menu)
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
#if QT_CONFIG(menu)
  //  QAccessibleInterface *QAccessibleMenuItem::parent() const
  QAccessibleInterface *parent() const override {
    if (taken[5]) {
      int cuteHandled = 0;
      CuteQAccessibleMenuItemCall5 cuteCall = reinterpret_cast<CuteQAccessibleMenuItemCall5>(taken[5]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QAccessibleInterface *>(cuteGiven);
    }
    return QAccessibleMenuItem::parent();
  }
#endif  // QT_CONFIG(menu)
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
#if QT_CONFIG(menu)
  //  QAccessibleInterface *QAccessibleMenuItem::child(int index) const
  QAccessibleInterface *child(int index) const override {
    if (taken[6]) {
      int cuteHandled = 0;
      CuteQAccessibleMenuItemCall6 cuteCall = reinterpret_cast<CuteQAccessibleMenuItemCall6>(taken[6]);
      void * cuteGiven = cuteCall(this, index, &cuteHandled);
      if (cuteHandled) return static_cast<QAccessibleInterface *>(cuteGiven);
    }
    return QAccessibleMenuItem::child(index);
  }
#endif  // QT_CONFIG(menu)
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
#if QT_CONFIG(menu)
  //  QObject *QAccessibleMenuItem::object() const
  QObject *object() const override {
    if (taken[7]) {
      int cuteHandled = 0;
      CuteQAccessibleMenuItemCall7 cuteCall = reinterpret_cast<CuteQAccessibleMenuItemCall7>(taken[7]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QObject *>(cuteGiven);
    }
    return QAccessibleMenuItem::object();
  }
#endif  // QT_CONFIG(menu)
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
#if QT_CONFIG(menu)
  //  QWindow *QAccessibleMenuItem::window() const
  QWindow *window() const override {
    if (taken[8]) {
      int cuteHandled = 0;
      CuteQAccessibleMenuItemCall8 cuteCall = reinterpret_cast<CuteQAccessibleMenuItemCall8>(taken[8]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QWindow *>(cuteGiven);
    }
    return QAccessibleMenuItem::window();
  }
#endif  // QT_CONFIG(menu)
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
#if QT_CONFIG(menu)
  //  QRect QAccessibleMenuItem::rect() const
  QRect rect() const override {
    if (taken[9]) {
      int cuteHandled = 0;
      CuteQAccessibleMenuItemCall9 cuteCall = reinterpret_cast<CuteQAccessibleMenuItemCall9>(taken[9]);
      const QRect * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QAccessibleMenuItem::rect();
  }
#endif  // QT_CONFIG(menu)
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
#if QT_CONFIG(menu)
  //  QAccessible::Role QAccessibleMenuItem::role() const
  QAccessible::Role role() const override {
    if (taken[10]) {
      int cuteHandled = 0;
      CuteQAccessibleMenuItemCall10 cuteCall = reinterpret_cast<CuteQAccessibleMenuItemCall10>(taken[10]);
      int cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QAccessible::Role>(cuteGiven);
    }
    return QAccessibleMenuItem::role();
  }
#endif  // QT_CONFIG(menu)
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
#if QT_CONFIG(menu)
  //  void QAccessibleMenuItem::setText(QAccessible::Text t, const QString
  //      &text)
  void setText(QAccessible::Text t, const QString &text) override {
    if (taken[11]) {
      int cuteHandled = 0;
      CuteQAccessibleMenuItemCall11 cuteCall = reinterpret_cast<CuteQAccessibleMenuItemCall11>(taken[11]);
      cuteCall(this, static_cast<int>(t), &text, &cuteHandled);
      if (cuteHandled) return;
    }
    QAccessibleMenuItem::setText(t, text);
  }
#endif  // QT_CONFIG(menu)
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
#if QT_CONFIG(menu)
  //  QAccessible::State QAccessibleMenuItem::state() const
  QAccessible::State state() const override {
    if (taken[12]) {
      int cuteHandled = 0;
      CuteQAccessibleMenuItemCall12 cuteCall = reinterpret_cast<CuteQAccessibleMenuItemCall12>(taken[12]);
      const QAccessible::State * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QAccessibleMenuItem::state();
  }
#endif  // QT_CONFIG(menu)
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
#if QT_CONFIG(menu)
  //  QString QAccessibleMenuItem::text(QAccessible::Text t) const
  QString text(QAccessible::Text t) const override {
    if (taken[13]) {
      int cuteHandled = 0;
      CuteQAccessibleMenuItemCall13 cuteCall = reinterpret_cast<CuteQAccessibleMenuItemCall13>(taken[13]);
      QString * cuteGiven = cuteCall(this, static_cast<int>(t), &cuteHandled);
      if (cuteHandled && cuteGiven) {
        QString cuteBack(*cuteGiven);
        delete cuteGiven;
        return cuteBack;
      }
    }
    return QAccessibleMenuItem::text(t);
  }
#endif  // QT_CONFIG(menu)
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
#if QT_CONFIG(menu)
  //  QStringList QAccessibleMenuItem::actionNames() const
  QStringList actionNames() const override {
    if (taken[14]) {
      int cuteHandled = 0;
      CuteQAccessibleMenuItemCall14 cuteCall = reinterpret_cast<CuteQAccessibleMenuItemCall14>(taken[14]);
      const QList<QString> * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QAccessibleMenuItem::actionNames();
  }
#endif  // QT_CONFIG(menu)
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
#if QT_CONFIG(menu)
  //  void QAccessibleMenuItem::doAction(const QString &actionName)
  void doAction(const QString &actionName) override {
    if (taken[15]) {
      int cuteHandled = 0;
      CuteQAccessibleMenuItemCall15 cuteCall = reinterpret_cast<CuteQAccessibleMenuItemCall15>(taken[15]);
      cuteCall(this, &actionName, &cuteHandled);
      if (cuteHandled) return;
    }
    QAccessibleMenuItem::doAction(actionName);
  }
#endif  // QT_CONFIG(menu)
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
#if QT_CONFIG(menu)
  //  QStringList QAccessibleMenuItem::keyBindingsForAction(const QString
  //      &actionName) const
  QStringList keyBindingsForAction(
      const QString &actionName) const override {
    if (taken[16]) {
      int cuteHandled = 0;
      CuteQAccessibleMenuItemCall16 cuteCall = reinterpret_cast<CuteQAccessibleMenuItemCall16>(taken[16]);
      const QList<QString> * cuteGiven = cuteCall(this, &actionName, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QAccessibleMenuItem::keyBindingsForAction(actionName);
  }
#endif  // QT_CONFIG(menu)
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
  //  QAccessibleInterface *QAccessibleInterface::focusChild() const
  QAccessibleInterface *focusChild() const override {
    if (taken[17]) {
      int cuteHandled = 0;
      CuteQAccessibleMenuItemCall17 cuteCall = reinterpret_cast<CuteQAccessibleMenuItemCall17>(taken[17]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QAccessibleInterface *>(cuteGiven);
    }
    return QAccessibleInterface::focusChild();
  }
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
  //  QColor QAccessibleInterface::foregroundColor() const
  QColor foregroundColor() const override {
    if (taken[18]) {
      int cuteHandled = 0;
      CuteQAccessibleMenuItemCall18 cuteCall = reinterpret_cast<CuteQAccessibleMenuItemCall18>(taken[18]);
      const QColor * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QAccessibleInterface::foregroundColor();
  }
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
  //  QColor QAccessibleInterface::backgroundColor() const
  QColor backgroundColor() const override {
    if (taken[19]) {
      int cuteHandled = 0;
      CuteQAccessibleMenuItemCall19 cuteCall = reinterpret_cast<CuteQAccessibleMenuItemCall19>(taken[19]);
      const QColor * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QAccessibleInterface::backgroundColor();
  }
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
  //  void QAccessibleInterface::virtual_hook(int id, void *data)
  void virtual_hook(int id, void *data) override {
    if (taken[20]) {
      int cuteHandled = 0;
      CuteQAccessibleMenuItemCall20 cuteCall = reinterpret_cast<CuteQAccessibleMenuItemCall20>(taken[20]);
      cuteCall(this, id, data, &cuteHandled);
      if (cuteHandled) return;
    }
    QAccessibleInterface::virtual_hook(id, data);
  }
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
  //  QString QAccessibleActionInterface::localizedActionName(const QString
  //      &name) const
  QString localizedActionName(const QString &name) const override {
    if (taken[21]) {
      int cuteHandled = 0;
      CuteQAccessibleMenuItemCall21 cuteCall = reinterpret_cast<CuteQAccessibleMenuItemCall21>(taken[21]);
      QString * cuteGiven = cuteCall(this, &name, &cuteHandled);
      if (cuteHandled && cuteGiven) {
        QString cuteBack(*cuteGiven);
        delete cuteGiven;
        return cuteBack;
      }
    }
    return QAccessibleActionInterface::localizedActionName(name);
  }
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
  //  QString QAccessibleActionInterface::localizedActionDescription(const
  //      QString &name) const
  QString localizedActionDescription(const QString &name) const override {
    if (taken[22]) {
      int cuteHandled = 0;
      CuteQAccessibleMenuItemCall22 cuteCall = reinterpret_cast<CuteQAccessibleMenuItemCall22>(taken[22]);
      QString * cuteGiven = cuteCall(this, &name, &cuteHandled);
      if (cuteHandled && cuteGiven) {
        QString cuteBack(*cuteGiven);
        delete cuteGiven;
        return cuteBack;
      }
    }
    return QAccessibleActionInterface::localizedActionDescription(name);
  }
#endif  // QT_CONFIG(accessibility)
};

//  QAccessibleMenuItem::~QAccessibleMenuItem()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QAccessibleMenuItemD1Ev(QAccessibleMenuItem *self) {
  delete self;
}

//  void *QAccessibleMenuItem::interface_cast(QAccessible::InterfaceType t)
extern "C" Q_DECL_EXPORT
void *ritual_ZN19QAccessibleMenuItem14interface_castEN11QAccessible13InterfaceTypeE(
    QAccessibleMenuItem *self,
    QAccessible::InterfaceType t) {
  return self->interface_cast(t);
}

//  int QAccessibleMenuItem::childCount() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK19QAccessibleMenuItem10childCountEv(
    const QAccessibleMenuItem *self) {
  return self->childCount();
}

//  QAccessibleInterface *QAccessibleMenuItem::childAt(int x, int y) const
extern "C" Q_DECL_EXPORT
QAccessibleInterface *ritual_ZNK19QAccessibleMenuItem7childAtEii(
    const QAccessibleMenuItem *self,
    int x,
    int y) {
  return self->childAt(x, y);
}

//  bool QAccessibleMenuItem::isValid() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK19QAccessibleMenuItem7isValidEv(
    const QAccessibleMenuItem *self) {
  return self->isValid();
}

//  int QAccessibleMenuItem::indexOfChild(const QAccessibleInterface *child)
//      const
extern "C" Q_DECL_EXPORT
int ritual_ZNK19QAccessibleMenuItem12indexOfChildEPK20QAccessibleInterface(
    const QAccessibleMenuItem *self,
    const QAccessibleInterface *child) {
  return self->indexOfChild(child);
}

//  QAccessibleInterface *QAccessibleMenuItem::parent() const
extern "C" Q_DECL_EXPORT
QAccessibleInterface *ritual_ZNK19QAccessibleMenuItem6parentEv(
    const QAccessibleMenuItem *self) {
  return self->parent();
}

//  QAccessibleInterface *QAccessibleMenuItem::child(int index) const
extern "C" Q_DECL_EXPORT
QAccessibleInterface *ritual_ZNK19QAccessibleMenuItem5childEi(
    const QAccessibleMenuItem *self,
    int index) {
  return self->child(index);
}

//  QObject *QAccessibleMenuItem::object() const
extern "C" Q_DECL_EXPORT
QObject *ritual_ZNK19QAccessibleMenuItem6objectEv(
    const QAccessibleMenuItem *self) {
  return self->object();
}

//  QWindow *QAccessibleMenuItem::window() const
extern "C" Q_DECL_EXPORT
QWindow *ritual_ZNK19QAccessibleMenuItem6windowEv(
    const QAccessibleMenuItem *self) {
  return self->window();
}

//  QRect QAccessibleMenuItem::rect() const
extern "C" Q_DECL_EXPORT
QRect *ritual_ZNK19QAccessibleMenuItem4rectEv(
    const QAccessibleMenuItem *self) {
  return new QRect(self->rect());
}

//  QAccessible::Role QAccessibleMenuItem::role() const
extern "C" Q_DECL_EXPORT
QAccessible::Role ritual_ZNK19QAccessibleMenuItem4roleEv(
    const QAccessibleMenuItem *self) {
  return self->role();
}

//  void QAccessibleMenuItem::setText(QAccessible::Text t, const QString
//      &text)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QAccessibleMenuItem7setTextEN11QAccessible4TextERK7QString(
    QAccessibleMenuItem *self,
    QAccessible::Text t,
    const QString *text) {
  self->setText(t, *text);
}

//  QAccessible::State QAccessibleMenuItem::state() const
extern "C" Q_DECL_EXPORT
QAccessible::State *ritual_ZNK19QAccessibleMenuItem5stateEv(
    const QAccessibleMenuItem *self) {
  return new QAccessible::State(self->state());
}

//  QString QAccessibleMenuItem::text(QAccessible::Text t) const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK19QAccessibleMenuItem4textEN11QAccessible4TextE(
    const QAccessibleMenuItem *self,
    QAccessible::Text t) {
  return new QString(self->text(t));
}

//  QStringList QAccessibleMenuItem::actionNames() const
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_ZNK19QAccessibleMenuItem11actionNamesEv(
    const QAccessibleMenuItem *self) {
  return new QList<QString>(self->actionNames());
}

//  void QAccessibleMenuItem::doAction(const QString &actionName)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QAccessibleMenuItem8doActionERK7QString(
    QAccessibleMenuItem *self,
    const QString *actionName) {
  self->doAction(*actionName);
}

//  QStringList QAccessibleMenuItem::keyBindingsForAction(const QString
//      &actionName) const
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_ZNK19QAccessibleMenuItem20keyBindingsForActionERK7QString(
    const QAccessibleMenuItem *self,
    const QString *actionName) {
  return new QList<QString>(self->keyBindingsForAction(*actionName));
}

#if QT_CONFIG(accessibility)
#if QT_CONFIG(menu)
//  QWidget *QAccessibleMenuItem::owner() const
extern "C" Q_DECL_EXPORT
QWidget *ritual_ZNK19QAccessibleMenuItem5ownerEv(
    const QAccessibleMenuItem *self) {
  return self->owner();
}
#endif  // QT_CONFIG(menu)
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
#if QT_CONFIG(menu)
//  QAction *QAccessibleMenuItem::action() const
extern "C" Q_DECL_EXPORT
QAction *ritual_ZNK19QAccessibleMenuItem6actionEv(
    const QAccessibleMenuItem *self) {
  return self->action();
}
#endif  // QT_CONFIG(menu)
#endif  // QT_CONFIG(accessibility)

//  QAccessibleMenuItem as the QAccessibleActionInterface it is built on
extern "C" Q_DECL_EXPORT
QAccessibleActionInterface *ritual_cast_QAccessibleMenuItem_QAccessibleActionInterface(
    QAccessibleMenuItem *self) {
  return static_cast<QAccessibleActionInterface *>(self);
}

//  a Python function taken by a CuteQAccessibleMenuItem, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QAccessibleMenuItem(
    QAccessibleMenuItem *self,
    const char *key,
    void *call) {
  return static_cast<CuteQAccessibleMenuItem *>(self)->take(key, call);
}

#if QT_CONFIG(accessibility)
#if QT_CONFIG(menu)
//  void *QAccessibleMenuItem::interface_cast(QAccessible::InterfaceType t)
extern "C" Q_DECL_EXPORT
void *ritual_own_ZN19QAccessibleMenuItem14interface_castEN11QAccessible13InterfaceTypeE(
    QAccessibleMenuItem *self,
    QAccessible::InterfaceType t) {
  return self->QAccessibleMenuItem::interface_cast(t);
}
#endif  // QT_CONFIG(menu)
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
#if QT_CONFIG(menu)
//  int QAccessibleMenuItem::childCount() const
extern "C" Q_DECL_EXPORT
int ritual_own_ZNK19QAccessibleMenuItem10childCountEv(
    const QAccessibleMenuItem *self) {
  return self->QAccessibleMenuItem::childCount();
}
#endif  // QT_CONFIG(menu)
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
#if QT_CONFIG(menu)
//  QAccessibleInterface *QAccessibleMenuItem::childAt(int x, int y) const
extern "C" Q_DECL_EXPORT
QAccessibleInterface *ritual_own_ZNK19QAccessibleMenuItem7childAtEii(
    const QAccessibleMenuItem *self,
    int x,
    int y) {
  return self->QAccessibleMenuItem::childAt(x, y);
}
#endif  // QT_CONFIG(menu)
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
#if QT_CONFIG(menu)
//  bool QAccessibleMenuItem::isValid() const
extern "C" Q_DECL_EXPORT
bool ritual_own_ZNK19QAccessibleMenuItem7isValidEv(
    const QAccessibleMenuItem *self) {
  return self->QAccessibleMenuItem::isValid();
}
#endif  // QT_CONFIG(menu)
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
#if QT_CONFIG(menu)
//  int QAccessibleMenuItem::indexOfChild(const QAccessibleInterface *child)
//      const
extern "C" Q_DECL_EXPORT
int ritual_own_ZNK19QAccessibleMenuItem12indexOfChildEPK20QAccessibleInterface(
    const QAccessibleMenuItem *self,
    const QAccessibleInterface *child) {
  return self->QAccessibleMenuItem::indexOfChild(child);
}
#endif  // QT_CONFIG(menu)
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
#if QT_CONFIG(menu)
//  QAccessibleInterface *QAccessibleMenuItem::parent() const
extern "C" Q_DECL_EXPORT
QAccessibleInterface *ritual_own_ZNK19QAccessibleMenuItem6parentEv(
    const QAccessibleMenuItem *self) {
  return self->QAccessibleMenuItem::parent();
}
#endif  // QT_CONFIG(menu)
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
#if QT_CONFIG(menu)
//  QAccessibleInterface *QAccessibleMenuItem::child(int index) const
extern "C" Q_DECL_EXPORT
QAccessibleInterface *ritual_own_ZNK19QAccessibleMenuItem5childEi(
    const QAccessibleMenuItem *self,
    int index) {
  return self->QAccessibleMenuItem::child(index);
}
#endif  // QT_CONFIG(menu)
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
#if QT_CONFIG(menu)
//  QObject *QAccessibleMenuItem::object() const
extern "C" Q_DECL_EXPORT
QObject *ritual_own_ZNK19QAccessibleMenuItem6objectEv(
    const QAccessibleMenuItem *self) {
  return self->QAccessibleMenuItem::object();
}
#endif  // QT_CONFIG(menu)
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
#if QT_CONFIG(menu)
//  QWindow *QAccessibleMenuItem::window() const
extern "C" Q_DECL_EXPORT
QWindow *ritual_own_ZNK19QAccessibleMenuItem6windowEv(
    const QAccessibleMenuItem *self) {
  return self->QAccessibleMenuItem::window();
}
#endif  // QT_CONFIG(menu)
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
#if QT_CONFIG(menu)
//  QRect QAccessibleMenuItem::rect() const
extern "C" Q_DECL_EXPORT
QRect *ritual_own_ZNK19QAccessibleMenuItem4rectEv(
    const QAccessibleMenuItem *self) {
  return new QRect(self->QAccessibleMenuItem::rect());
}
#endif  // QT_CONFIG(menu)
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
#if QT_CONFIG(menu)
//  QAccessible::Role QAccessibleMenuItem::role() const
extern "C" Q_DECL_EXPORT
QAccessible::Role ritual_own_ZNK19QAccessibleMenuItem4roleEv(
    const QAccessibleMenuItem *self) {
  return self->QAccessibleMenuItem::role();
}
#endif  // QT_CONFIG(menu)
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
#if QT_CONFIG(menu)
//  void QAccessibleMenuItem::setText(QAccessible::Text t, const QString
//      &text)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN19QAccessibleMenuItem7setTextEN11QAccessible4TextERK7QString(
    QAccessibleMenuItem *self,
    QAccessible::Text t,
    const QString *text) {
  self->QAccessibleMenuItem::setText(t, *text);
}
#endif  // QT_CONFIG(menu)
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
#if QT_CONFIG(menu)
//  QAccessible::State QAccessibleMenuItem::state() const
extern "C" Q_DECL_EXPORT
QAccessible::State *ritual_own_ZNK19QAccessibleMenuItem5stateEv(
    const QAccessibleMenuItem *self) {
  return new QAccessible::State(self->QAccessibleMenuItem::state());
}
#endif  // QT_CONFIG(menu)
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
#if QT_CONFIG(menu)
//  void QAccessibleMenuItem::doAction(const QString &actionName)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN19QAccessibleMenuItem8doActionERK7QString(
    QAccessibleMenuItem *self,
    const QString *actionName) {
  self->QAccessibleMenuItem::doAction(*actionName);
}
#endif  // QT_CONFIG(menu)
#endif  // QT_CONFIG(accessibility)

#endif  // QT_CONFIG(menu)
#endif  // QT_CONFIG(accessibility)
#endif  // QT_CONFIG(accessibility)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
#if QT_CONFIG(menu)

//  reads the data member QAction * QAccessibleMenuItem::m_action
extern "C" Q_DECL_EXPORT
QAction *ritual_get_19QAccessibleMenuItem8m_action(
    QAccessibleMenuItem *self) {
  return self->m_action;
}

//  writes the data member QAction * QAccessibleMenuItem::m_action
extern "C" Q_DECL_EXPORT
void ritual_set_19QAccessibleMenuItem8m_action(
    QAccessibleMenuItem *self,
    QAction *value) {
  self->m_action = value;
}

#endif  // QT_CONFIG(menu)
#endif  // QT_CONFIG(accessibility)
#endif  // QT_CONFIG(accessibility)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
#if QT_CONFIG(menu)

#if QT_CONFIG(accessibility)
#if QT_CONFIG(menu)
//  QStringList QAccessibleMenuItem::actionNames() const
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_own_ZNK19QAccessibleMenuItem11actionNamesEv(
    const QAccessibleMenuItem *self) {
  return new QList<QString>(self->QAccessibleMenuItem::actionNames());
}
#endif  // QT_CONFIG(menu)
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
#if QT_CONFIG(menu)
//  QStringList QAccessibleMenuItem::keyBindingsForAction(const QString
//      &actionName) const
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_own_ZNK19QAccessibleMenuItem20keyBindingsForActionERK7QString(
    const QAccessibleMenuItem *self,
    const QString *actionName) {
  return new QList<QString>(
      self->QAccessibleMenuItem::keyBindingsForAction(
          *actionName));
}
#endif  // QT_CONFIG(menu)
#endif  // QT_CONFIG(accessibility)

#endif  // QT_CONFIG(menu)
#endif  // QT_CONFIG(accessibility)
#endif  // QT_CONFIG(accessibility)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtWidgets/qwidget.h>

#if QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
#if QT_CONFIG(menu)

//  reads the data member QPointer<QWidget> QAccessibleMenuItem::m_owner
extern "C" Q_DECL_EXPORT
QWidget *ritual_get_19QAccessibleMenuItem7m_owner(
    QAccessibleMenuItem *self) {
  return (self->m_owner).data();
}

//  writes the data member QPointer<QWidget> QAccessibleMenuItem::m_owner
extern "C" Q_DECL_EXPORT
void ritual_set_19QAccessibleMenuItem7m_owner(
    QAccessibleMenuItem *self,
    QWidget *value) {
  self->m_owner = QPointer<QWidget>(value);
}

#endif  // QT_CONFIG(menu)
#endif  // QT_CONFIG(accessibility)
#endif  // QT_CONFIG(accessibility)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
#if QT_CONFIG(menu)

//  the QMetaType of QAccessibleMenuItem, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QAccessibleMenuItem() {
  return new QMetaType(QMetaType::fromType<QAccessibleMenuItem>());
}

#endif  // QT_CONFIG(menu)
#endif  // QT_CONFIG(accessibility)
#endif  // QT_CONFIG(accessibility)
