//  Written by dev_tooling.RitualGenerator from the records of
//  QtWidgets/6.12.0/QtWidgets/private/simplewidgets_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtGui/qtguiglobal.h>
#include <QtWidgets/qtwidgetsglobal.h>
#include <QtWidgets/private/qtwidgetsglobal_p.h>
#if QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
#if QT_CONFIG(toolbutton)
#include <QtWidgets/private/qtwidgetsglobal_p.h>
#include <QtWidgets/QtWidgets>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtWidgets/private/simplewidgets_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/qaccessible.h>
#include <QtCore/qstring.h>
#include <QtCore/qrect.h>
#include <QtCore/qvariant.h>
#include <QtGui/qcolor.h>
#include <QtCore/qlist.h>
#include <cstring>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtWidgets/private/simplewidgets_p.h>
#if QT_CONFIG(abstractbutton)
#include <QtWidgets/qabstractbutton.h>
#endif
#if QT_CONFIG(checkbox)
#include <QtWidgets/qcheckbox.h>
#endif
#if QT_CONFIG(pushbutton)
#include <QtWidgets/qpushbutton.h>
#endif
#if QT_CONFIG(progressbar)
#include <QtWidgets/qprogressbar.h>
#endif
#if QT_CONFIG(statusbar)
#include <QtWidgets/qstatusbar.h>
#endif
#if QT_CONFIG(radiobutton)
#include <QtWidgets/qradiobutton.h>
#endif
#if QT_CONFIG(toolbutton)
#include <QtWidgets/qtoolbutton.h>
#endif
#if QT_CONFIG(menu)
#include <QtWidgets/qmenu.h>
#endif
#if QT_CONFIG(label)
#include <QtWidgets/qlabel.h>
#endif
#if QT_CONFIG(groupbox)
#include <QtWidgets/qgroupbox.h>
#endif
#if QT_CONFIG(lcdnumber)
#include <QtWidgets/qlcdnumber.h>
#endif
#if QT_CONFIG(lineedit)
#include <QtWidgets/qlineedit.h>
#include <QtWidgets/private/qlineedit_p.h>
#endif
#ifndef QT_NO_PICTURE
#include <QtGui/qpicture.h>
#endif
#if QT_CONFIG(messagebox)
#include <QtWidgets/qmessagebox.h>
#endif
#include <QtWidgets/qstyle.h>
#include <QtWidgets/qstyleoption.h>
#include <QtGui/qtextdocument.h>
#include <QtGui/qwindow.h>
#include <QtWidgets/private/qwindowcontainer_p.h>
#include <QtCore/qvarlengtharray.h>
#if QT_CONFIG(accessibility)
#include <QtGui/private/qaccessiblehelper_p.h>
#endif
#include <QtGui/qvalidator.h>
#ifdef Q_OS_MACOS
#include <QtWidgets/qfocusframe.h>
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

using namespace Qt::StringLiterals;

//  from src/widgets/accessible/simplewidgets.cpp, line 87, as _ZN17QAccessibleButtonC2EP7QWidget
#if QT_CONFIG(accessibility)
#if QT_CONFIG(abstractbutton)
inline QAccessibleButton::QAccessibleButton(QWidget *w)
: QAccessibleWidgetV2(w)
{
    Q_ASSERT(button());

    // FIXME: The checkable state of the button is dynamic,
    // while we only update the controlling signal once :(
    if (button()->isCheckable())
        addControllingSignal("toggled(bool)"_L1);
    else
        addControllingSignal("clicked()"_L1);
}
#endif  // QT_CONFIG(abstractbutton)
#endif  // QT_CONFIG(accessibility)

//  from src/widgets/accessible/simplewidgets.cpp, line 373, as _ZN21QAccessibleToolButton8doActionERK7QString
#if QT_CONFIG(accessibility)
#if QT_CONFIG(toolbutton)
inline void QAccessibleToolButton::doAction(const QString &actionName)
{
    if (!widget()->isEnabled())
        return;

    if (actionName == pressAction()) {
        button()->click();
    } else if (actionName == showMenuAction()) {
#if QT_CONFIG(menu)
        if (toolButton()->popupMode() != QToolButton::InstantPopup) {
            toolButton()->setDown(true);
            toolButton()->showMenu();
        }
#endif
    } else {
        QAccessibleButton::doAction(actionName);
    }

}
#endif  // QT_CONFIG(toolbutton)
#endif  // QT_CONFIG(accessibility)

//  from src/widgets/accessible/simplewidgets.cpp, line 252, as _ZNK17QAccessibleButton20keyBindingsForActionERK7QString
#if QT_CONFIG(accessibility)
#if QT_CONFIG(abstractbutton)
inline QStringList QAccessibleButton::keyBindingsForAction(const QString &actionName) const
{
    if (actionName == pressAction()) {
#ifndef QT_NO_SHORTCUT
        return QStringList() << button()->shortcut().toString();
#endif
    }
    return QStringList();
}
#endif  // QT_CONFIG(abstractbutton)
#endif  // QT_CONFIG(accessibility)

//  from src/widgets/accessible/simplewidgets.cpp, line 168, as _ZNK17QAccessibleButton4rectEv
#if QT_CONFIG(accessibility)
#if QT_CONFIG(abstractbutton)
inline QRect QAccessibleButton::rect() const
{
    QAbstractButton *ab = button();
    if (!ab->isVisible())
        return QRect();

#if QT_CONFIG(checkbox)
    if (QCheckBox *cb = qobject_cast<QCheckBox *>(ab)) {
        QPoint wpos = cb->mapToGlobal(QPoint(0, 0));
        QStyleOptionButton opt;
        cb->initStyleOption(&opt);
        return cb->style()->subElementRect(QStyle::SE_CheckBoxClickRect, &opt, cb).translated(wpos);
    }
#endif
#if QT_CONFIG(radiobutton)
    else if (QRadioButton *rb = qobject_cast<QRadioButton *>(ab)) {
        QPoint wpos = rb->mapToGlobal(QPoint(0, 0));
        QStyleOptionButton opt;
        rb->initStyleOption(&opt);
        return rb->style()->subElementRect(QStyle::SE_RadioButtonClickRect, &opt, rb).translated(wpos);
    }
#endif
    return QAccessibleWidgetV2::rect();
}
#endif  // QT_CONFIG(abstractbutton)
#endif  // QT_CONFIG(accessibility)

//  from src/widgets/accessible/simplewidgets.cpp, line 324, as _ZNK21QAccessibleToolButton10childCountEv
#if QT_CONFIG(accessibility)
#if QT_CONFIG(toolbutton)
inline int QAccessibleToolButton::childCount() const
{
    return isSplitButton() ? 1 : 0;
}
#endif  // QT_CONFIG(toolbutton)
#endif  // QT_CONFIG(accessibility)

//  from src/widgets/accessible/simplewidgets.cpp, line 359, as _ZNK21QAccessibleToolButton11actionNamesEv
#if QT_CONFIG(accessibility)
#if QT_CONFIG(toolbutton)
inline QStringList QAccessibleToolButton::actionNames() const
{
    QStringList names;
    if (widget()->isEnabled()) {
#if QT_CONFIG(menu)
        if (toolButton()->menu())
            names << showMenuAction();
        if (toolButton()->popupMode() != QToolButton::InstantPopup)
            names << QAccessibleButton::actionNames();
#endif
    }
    return names;
}
#endif  // QT_CONFIG(toolbutton)
#endif  // QT_CONFIG(accessibility)

//  from src/widgets/accessible/simplewidgets.cpp, line 329, as _ZNK21QAccessibleToolButton4roleEv
#if QT_CONFIG(accessibility)
#if QT_CONFIG(toolbutton)
inline QAccessible::Role QAccessibleToolButton::role() const
{
#if QT_CONFIG(menu)
    QToolButton *tb = toolButton();
    if (!menu())
        return tb->isCheckable() ? QAccessible::CheckBox : QAccessible::PushButton;
    else if (tb->popupMode() == QToolButton::DelayedPopup)
        return QAccessible::ButtonDropDown;
#endif

    return QAccessible::ButtonMenu;
}
#endif  // QT_CONFIG(toolbutton)
#endif  // QT_CONFIG(accessibility)

//  from src/widgets/accessible/simplewidgets.cpp, line 342, as _ZNK21QAccessibleToolButton5childEi
#if QT_CONFIG(accessibility)
#if QT_CONFIG(toolbutton)
inline QAccessibleInterface *QAccessibleToolButton::child(int index) const
{
#if QT_CONFIG(menu)
    if (index == 0 && menu())
        return QAccessible::queryAccessibleInterface(menu());
#else
    Q_UNUSED(index);
#endif
    return nullptr;
}
#endif  // QT_CONFIG(toolbutton)
#endif  // QT_CONFIG(accessibility)

//  from src/widgets/accessible/simplewidgets.cpp, line 312, as _ZNK21QAccessibleToolButton5stateEv
#if QT_CONFIG(accessibility)
#if QT_CONFIG(toolbutton)
inline QAccessible::State QAccessibleToolButton::state() const
{
    QAccessible::State st = QAccessibleButton::state();
    if (toolButton()->autoRaise())
        st.hotTracked = true;
#if QT_CONFIG(menu)
    if (menu())
        st.hasPopup = true;
#endif
    return st;
}
#endif  // QT_CONFIG(toolbutton)
#endif  // QT_CONFIG(accessibility)

//  from src/widgets/accessible/simplewidgets.cpp, line 135, as _ZNK17QAccessibleButton5stateEv
#if QT_CONFIG(accessibility)
#if QT_CONFIG(abstractbutton)
inline QAccessible::State QAccessibleButton::state() const
{
    QAccessible::State state = QAccessibleWidgetV2::state();

    QAbstractButton *b = button();
#if QT_CONFIG(checkbox)
    QCheckBox *cb = qobject_cast<QCheckBox *>(b);
#endif
    if (b->isCheckable())
        state.checkable = true;
    if (b->isChecked())
        state.checked = true;
#if QT_CONFIG(checkbox)
    if (cb && cb->checkState() == Qt::PartiallyChecked)
        state.checkStateMixed = true;
#endif
    if (b->isDown())
        state.pressed = true;
#if QT_CONFIG(pushbutton)
    QPushButton *pb = qobject_cast<QPushButton*>(b);
    if (pb) {
        if (pb->isDefault())
            state.defaultButton = true;
#if QT_CONFIG(menu)
        if (pb->menu())
            state.hasPopup = true;
#endif
    }
#endif

    return state;
}
#endif  // QT_CONFIG(abstractbutton)
#endif  // QT_CONFIG(accessibility)

//  from src/widgets/accessible/simplewidgets.cpp, line 232, as _ZN17QAccessibleButton8doActionERK7QString
#if QT_CONFIG(accessibility)
#if QT_CONFIG(abstractbutton)
inline void QAccessibleButton::doAction(const QString &actionName)
{
    if (!widget()->isEnabled())
        return;
    if (actionName == pressAction() ||
        actionName == showMenuAction()) {
#if QT_CONFIG(menu)
        QPushButton *pb = qobject_cast<QPushButton*>(object());
        if (pb && pb->menu())
            pb->showMenu();
        else
#endif
            button()->animateClick();
    } else if (actionName == toggleAction()) {
        button()->toggle();
    } else {
        QAccessibleWidgetV2::doAction(actionName);
    }
}
#endif  // QT_CONFIG(abstractbutton)
#endif  // QT_CONFIG(accessibility)

//  from src/widgets/accessible/simplewidgets.cpp, line 101, as _ZNK17QAccessibleButton6buttonEv
#if QT_CONFIG(accessibility)
#if QT_CONFIG(abstractbutton)
inline QAbstractButton *QAccessibleButton::button() const
{
    return qobject_cast<QAbstractButton*>(object());
}
#endif  // QT_CONFIG(abstractbutton)
#endif  // QT_CONFIG(accessibility)

//  from src/widgets/accessible/simplewidgets.cpp, line 282, as _ZNK21QAccessibleToolButton10toolButtonEv
#if QT_CONFIG(accessibility)
#if QT_CONFIG(toolbutton)
inline QToolButton *QAccessibleToolButton::toolButton() const
{
    return qobject_cast<QToolButton*>(object());
}
#endif  // QT_CONFIG(toolbutton)
#endif  // QT_CONFIG(accessibility)

//  from src/widgets/accessible/simplewidgets.cpp, line 290, as _ZNK21QAccessibleToolButton13isSplitButtonEv
#if QT_CONFIG(accessibility)
#if QT_CONFIG(toolbutton)
inline bool QAccessibleToolButton::isSplitButton() const
{
#if QT_CONFIG(menu)
    return menu() && toolButton()->popupMode() == QToolButton::MenuButtonPopup;
#else
    return false;
#endif
}
#endif  // QT_CONFIG(toolbutton)
#endif  // QT_CONFIG(accessibility)

//  from src/widgets/accessible/simplewidgets.cpp, line 300, as _ZNK21QAccessibleToolButton4menuEv
#if QT_CONFIG(accessibility)
#if QT_CONFIG(toolbutton)
#if QT_CONFIG(menu)
inline QMenu *QAccessibleToolButton::menu() const
{
    if (QMenu *menu = toolButton()->menu())
        return menu;

    if (QAction *defaultAction = toolButton()->defaultAction())
        return defaultAction->menu();

    return nullptr;
}
#endif  // QT_CONFIG(menu)
#endif  // QT_CONFIG(toolbutton)
#endif  // QT_CONFIG(accessibility)

//  from src/widgets/accessible/simplewidgets.cpp, line 210, as _ZNK17QAccessibleButton11actionNamesEv
#if QT_CONFIG(accessibility)
#if QT_CONFIG(abstractbutton)
inline QStringList QAccessibleButton::actionNames() const
{
    QStringList names;
    if (widget()->isEnabled()) {
        switch (role()) {
        case QAccessible::ButtonMenu:
            names << showMenuAction();
            break;
        case QAccessible::RadioButton:
            names << toggleAction();
            break;
        default:
            if (button()->isCheckable())
                names <<  toggleAction();
            names << pressAction();
            break;
        }
    }
    names << QAccessibleWidgetV2::actionNames();
    return names;
}
#endif  // QT_CONFIG(abstractbutton)
#endif  // QT_CONFIG(accessibility)
//  -----------------------------------------------------------------------

//  A QAccessibleToolButton that Python can take functions over in. Every QAccessibleToolButton
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if QT_CONFIG(accessibility)
#if QT_CONFIG(toolbutton)
typedef const QAccessible::State * (*CuteQAccessibleToolButtonCall0)(const void *, int *);
#endif  // QT_CONFIG(toolbutton)
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
#if QT_CONFIG(toolbutton)
typedef int (*CuteQAccessibleToolButtonCall1)(const void *, int *);
#endif  // QT_CONFIG(toolbutton)
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
#if QT_CONFIG(toolbutton)
typedef int (*CuteQAccessibleToolButtonCall2)(const void *, int *);
#endif  // QT_CONFIG(toolbutton)
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
#if QT_CONFIG(toolbutton)
typedef void * (*CuteQAccessibleToolButtonCall3)(const void *, int, int *);
#endif  // QT_CONFIG(toolbutton)
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
#if QT_CONFIG(toolbutton)
typedef const QList<QString> * (*CuteQAccessibleToolButtonCall4)(const void *, int *);
#endif  // QT_CONFIG(toolbutton)
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
#if QT_CONFIG(toolbutton)
typedef void (*CuteQAccessibleToolButtonCall5)(const void *, const QString *, int *);
#endif  // QT_CONFIG(toolbutton)
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
#if QT_CONFIG(abstractbutton)
typedef QString * (*CuteQAccessibleToolButtonCall6)(const void *, int, int *);
#endif  // QT_CONFIG(abstractbutton)
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
#if QT_CONFIG(abstractbutton)
typedef const QRect * (*CuteQAccessibleToolButtonCall7)(const void *, int *);
#endif  // QT_CONFIG(abstractbutton)
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
#if QT_CONFIG(abstractbutton)
typedef const QList<QString> * (*CuteQAccessibleToolButtonCall8)(const void *, const QString *, int *);
#endif  // QT_CONFIG(abstractbutton)
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef void * (*CuteQAccessibleToolButtonCall9)(const void *, int, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef const QList<QAccessible::Attribute> * (*CuteQAccessibleToolButtonCall10)(const void *, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef const QVariant * (*CuteQAccessibleToolButtonCall11)(const void *, int, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef bool (*CuteQAccessibleToolButtonCall12)(const void *, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef void * (*CuteQAccessibleToolButtonCall13)(const void *, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef int (*CuteQAccessibleToolButtonCall14)(const void *, const QAccessibleInterface *, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef void * (*CuteQAccessibleToolButtonCall15)(const void *, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef void * (*CuteQAccessibleToolButtonCall16)(const void *, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef const QColor * (*CuteQAccessibleToolButtonCall17)(const void *, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef const QColor * (*CuteQAccessibleToolButtonCall18)(const void *, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef void * (*CuteQAccessibleToolButtonCall19)(const void *, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef void (*CuteQAccessibleToolButtonCall20)(const void *, int, const QString *, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef void * (*CuteQAccessibleToolButtonCall21)(const void *, int, int, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef void (*CuteQAccessibleToolButtonCall22)(const void *, int, void *, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef QString * (*CuteQAccessibleToolButtonCall23)(const void *, const QString *, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef QString * (*CuteQAccessibleToolButtonCall24)(const void *, const QString *, int *);
#endif  // QT_CONFIG(accessibility)
class CuteQAccessibleToolButton : public QAccessibleToolButton {
public:
  using QAccessibleToolButton::QAccessibleToolButton;
  void *taken[25] = {};

  bool take(const char *key, void *call) {
#if QT_CONFIG(accessibility)
#if QT_CONFIG(toolbutton)
    if (!std::strcmp(key, "_ZNK20QAccessibleInterface5stateEv")) {
      taken[0] = call;
      return true;
    }
#endif  // QT_CONFIG(toolbutton)
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
#if QT_CONFIG(toolbutton)
    if (!std::strcmp(key, "_ZNK20QAccessibleInterface4roleEv")) {
      taken[1] = call;
      return true;
    }
#endif  // QT_CONFIG(toolbutton)
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
#if QT_CONFIG(toolbutton)
    if (!std::strcmp(key, "_ZNK20QAccessibleInterface10childCountEv")) {
      taken[2] = call;
      return true;
    }
#endif  // QT_CONFIG(toolbutton)
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
#if QT_CONFIG(toolbutton)
    if (!std::strcmp(key, "_ZNK20QAccessibleInterface5childEi")) {
      taken[3] = call;
      return true;
    }
#endif  // QT_CONFIG(toolbutton)
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
#if QT_CONFIG(toolbutton)
    if (!std::strcmp(key, "_ZNK26QAccessibleActionInterface11actionNamesEv")) {
      taken[4] = call;
      return true;
    }
#endif  // QT_CONFIG(toolbutton)
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
#if QT_CONFIG(toolbutton)
    if (!std::strcmp(key, "_ZN26QAccessibleActionInterface8doActionERK7QString")) {
      taken[5] = call;
      return true;
    }
#endif  // QT_CONFIG(toolbutton)
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
#if QT_CONFIG(abstractbutton)
    if (!std::strcmp(key, "_ZNK20QAccessibleInterface4textEN11QAccessible4TextE")) {
      taken[6] = call;
      return true;
    }
#endif  // QT_CONFIG(abstractbutton)
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
#if QT_CONFIG(abstractbutton)
    if (!std::strcmp(key, "_ZNK20QAccessibleInterface4rectEv")) {
      taken[7] = call;
      return true;
    }
#endif  // QT_CONFIG(abstractbutton)
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
#if QT_CONFIG(abstractbutton)
    if (!std::strcmp(key, "_ZNK26QAccessibleActionInterface20keyBindingsForActionERK7QString")) {
      taken[8] = call;
      return true;
    }
#endif  // QT_CONFIG(abstractbutton)
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZN20QAccessibleInterface14interface_castEN11QAccessible13InterfaceTypeE")) {
      taken[9] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZNK30QAccessibleAttributesInterface13attributeKeysEv")) {
      taken[10] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZNK30QAccessibleAttributesInterface14attributeValueEN11QAccessible9AttributeE")) {
      taken[11] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZNK20QAccessibleInterface7isValidEv")) {
      taken[12] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZNK20QAccessibleInterface6windowEv")) {
      taken[13] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZNK20QAccessibleInterface12indexOfChildEPKS_")) {
      taken[14] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZNK20QAccessibleInterface10focusChildEv")) {
      taken[15] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZNK20QAccessibleInterface6parentEv")) {
      taken[16] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZNK20QAccessibleInterface15foregroundColorEv")) {
      taken[17] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZNK20QAccessibleInterface15backgroundColorEv")) {
      taken[18] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZNK20QAccessibleInterface6objectEv")) {
      taken[19] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZN20QAccessibleInterface7setTextEN11QAccessible4TextERK7QString")) {
      taken[20] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZNK20QAccessibleInterface7childAtEii")) {
      taken[21] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZN20QAccessibleInterface12virtual_hookEiPv")) {
      taken[22] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZNK26QAccessibleActionInterface19localizedActionNameERK7QString")) {
      taken[23] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZNK26QAccessibleActionInterface26localizedActionDescriptionERK7QString")) {
      taken[24] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
    return false;
  }

#if QT_CONFIG(accessibility)
#if QT_CONFIG(toolbutton)
  //  QAccessible::State QAccessibleToolButton::state() const
  QAccessible::State state() const override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQAccessibleToolButtonCall0 cuteCall = reinterpret_cast<CuteQAccessibleToolButtonCall0>(taken[0]);
      const QAccessible::State * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QAccessibleToolButton::state();
  }
#endif  // QT_CONFIG(toolbutton)
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
#if QT_CONFIG(toolbutton)
  //  QAccessible::Role QAccessibleToolButton::role() const
  QAccessible::Role role() const override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQAccessibleToolButtonCall1 cuteCall = reinterpret_cast<CuteQAccessibleToolButtonCall1>(taken[1]);
      int cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QAccessible::Role>(cuteGiven);
    }
    return QAccessibleToolButton::role();
  }
#endif  // QT_CONFIG(toolbutton)
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
#if QT_CONFIG(toolbutton)
  //  int QAccessibleToolButton::childCount() const
  int childCount() const override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQAccessibleToolButtonCall2 cuteCall = reinterpret_cast<CuteQAccessibleToolButtonCall2>(taken[2]);
      int cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QAccessibleToolButton::childCount();
  }
#endif  // QT_CONFIG(toolbutton)
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
#if QT_CONFIG(toolbutton)
  //  QAccessibleInterface *QAccessibleToolButton::child(int index) const
  QAccessibleInterface *child(int index) const override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQAccessibleToolButtonCall3 cuteCall = reinterpret_cast<CuteQAccessibleToolButtonCall3>(taken[3]);
      void * cuteGiven = cuteCall(this, index, &cuteHandled);
      if (cuteHandled) return static_cast<QAccessibleInterface *>(cuteGiven);
    }
    return QAccessibleToolButton::child(index);
  }
#endif  // QT_CONFIG(toolbutton)
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
#if QT_CONFIG(toolbutton)
  //  QStringList QAccessibleToolButton::actionNames() const
  QStringList actionNames() const override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteQAccessibleToolButtonCall4 cuteCall = reinterpret_cast<CuteQAccessibleToolButtonCall4>(taken[4]);
      const QList<QString> * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QAccessibleToolButton::actionNames();
  }
#endif  // QT_CONFIG(toolbutton)
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
#if QT_CONFIG(toolbutton)
  //  void QAccessibleToolButton::doAction(const QString &actionName)
  void doAction(const QString &actionName) override {
    if (taken[5]) {
      int cuteHandled = 0;
      CuteQAccessibleToolButtonCall5 cuteCall = reinterpret_cast<CuteQAccessibleToolButtonCall5>(taken[5]);
      cuteCall(this, &actionName, &cuteHandled);
      if (cuteHandled) return;
    }
    QAccessibleToolButton::doAction(actionName);
  }
#endif  // QT_CONFIG(toolbutton)
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
#if QT_CONFIG(abstractbutton)
  //  QString QAccessibleButton::text(QAccessible::Text t) const
  QString text(QAccessible::Text t) const override {
    if (taken[6]) {
      int cuteHandled = 0;
      CuteQAccessibleToolButtonCall6 cuteCall = reinterpret_cast<CuteQAccessibleToolButtonCall6>(taken[6]);
      QString * cuteGiven = cuteCall(this, static_cast<int>(t), &cuteHandled);
      if (cuteHandled && cuteGiven) {
        QString cuteBack(*cuteGiven);
        delete cuteGiven;
        return cuteBack;
      }
    }
    return QAccessibleButton::text(t);
  }
#endif  // QT_CONFIG(abstractbutton)
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
#if QT_CONFIG(abstractbutton)
  //  QRect QAccessibleButton::rect() const
  QRect rect() const override {
    if (taken[7]) {
      int cuteHandled = 0;
      CuteQAccessibleToolButtonCall7 cuteCall = reinterpret_cast<CuteQAccessibleToolButtonCall7>(taken[7]);
      const QRect * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QAccessibleButton::rect();
  }
#endif  // QT_CONFIG(abstractbutton)
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
#if QT_CONFIG(abstractbutton)
  //  QStringList QAccessibleButton::keyBindingsForAction(const QString
  //      &actionName) const
  QStringList keyBindingsForAction(
      const QString &actionName) const override {
    if (taken[8]) {
      int cuteHandled = 0;
      CuteQAccessibleToolButtonCall8 cuteCall = reinterpret_cast<CuteQAccessibleToolButtonCall8>(taken[8]);
      const QList<QString> * cuteGiven = cuteCall(this, &actionName, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QAccessibleButton::keyBindingsForAction(actionName);
  }
#endif  // QT_CONFIG(abstractbutton)
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
  //  void *QAccessibleWidgetV2::interface_cast(QAccessible::InterfaceType
  //      t)
  void *interface_cast(QAccessible::InterfaceType t) override {
    if (taken[9]) {
      int cuteHandled = 0;
      CuteQAccessibleToolButtonCall9 cuteCall = reinterpret_cast<CuteQAccessibleToolButtonCall9>(taken[9]);
      void * cuteGiven = cuteCall(this, static_cast<int>(t), &cuteHandled);
      if (cuteHandled) return static_cast<void *>(cuteGiven);
    }
    return QAccessibleWidgetV2::interface_cast(t);
  }
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
  //  QList<QAccessible::Attribute> QAccessibleWidgetV2::attributeKeys()
  //      const
  QList<QAccessible::Attribute> attributeKeys() const override {
    if (taken[10]) {
      int cuteHandled = 0;
      CuteQAccessibleToolButtonCall10 cuteCall = reinterpret_cast<CuteQAccessibleToolButtonCall10>(taken[10]);
      const QList<QAccessible::Attribute> * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QAccessibleWidgetV2::attributeKeys();
  }
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
  //  QVariant QAccessibleWidgetV2::attributeValue(QAccessible::Attribute
  //      key) const
  QVariant attributeValue(QAccessible::Attribute key) const override {
    if (taken[11]) {
      int cuteHandled = 0;
      CuteQAccessibleToolButtonCall11 cuteCall = reinterpret_cast<CuteQAccessibleToolButtonCall11>(taken[11]);
      const QVariant * cuteGiven = cuteCall(this, static_cast<int>(key), &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QAccessibleWidgetV2::attributeValue(key);
  }
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
  //  bool QAccessibleWidget::isValid() const
  bool isValid() const override {
    if (taken[12]) {
      int cuteHandled = 0;
      CuteQAccessibleToolButtonCall12 cuteCall = reinterpret_cast<CuteQAccessibleToolButtonCall12>(taken[12]);
      bool cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QAccessibleWidget::isValid();
  }
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
  //  QWindow *QAccessibleWidget::window() const
  QWindow *window() const override {
    if (taken[13]) {
      int cuteHandled = 0;
      CuteQAccessibleToolButtonCall13 cuteCall = reinterpret_cast<CuteQAccessibleToolButtonCall13>(taken[13]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QWindow *>(cuteGiven);
    }
    return QAccessibleWidget::window();
  }
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
  //  int QAccessibleWidget::indexOfChild(const QAccessibleInterface
  //      *child) const
  int indexOfChild(const QAccessibleInterface *child) const override {
    if (taken[14]) {
      int cuteHandled = 0;
      CuteQAccessibleToolButtonCall14 cuteCall = reinterpret_cast<CuteQAccessibleToolButtonCall14>(taken[14]);
      int cuteGiven = cuteCall(this, child, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QAccessibleWidget::indexOfChild(child);
  }
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
  //  QAccessibleInterface *QAccessibleWidget::focusChild() const
  QAccessibleInterface *focusChild() const override {
    if (taken[15]) {
      int cuteHandled = 0;
      CuteQAccessibleToolButtonCall15 cuteCall = reinterpret_cast<CuteQAccessibleToolButtonCall15>(taken[15]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QAccessibleInterface *>(cuteGiven);
    }
    return QAccessibleWidget::focusChild();
  }
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
  //  QAccessibleInterface *QAccessibleWidget::parent() const
  QAccessibleInterface *parent() const override {
    if (taken[16]) {
      int cuteHandled = 0;
      CuteQAccessibleToolButtonCall16 cuteCall = reinterpret_cast<CuteQAccessibleToolButtonCall16>(taken[16]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QAccessibleInterface *>(cuteGiven);
    }
    return QAccessibleWidget::parent();
  }
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
  //  QColor QAccessibleWidget::foregroundColor() const
  QColor foregroundColor() const override {
    if (taken[17]) {
      int cuteHandled = 0;
      CuteQAccessibleToolButtonCall17 cuteCall = reinterpret_cast<CuteQAccessibleToolButtonCall17>(taken[17]);
      const QColor * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QAccessibleWidget::foregroundColor();
  }
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
  //  QColor QAccessibleWidget::backgroundColor() const
  QColor backgroundColor() const override {
    if (taken[18]) {
      int cuteHandled = 0;
      CuteQAccessibleToolButtonCall18 cuteCall = reinterpret_cast<CuteQAccessibleToolButtonCall18>(taken[18]);
      const QColor * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QAccessibleWidget::backgroundColor();
  }
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
  //  QObject *QAccessibleObject::object() const
  QObject *object() const override {
    if (taken[19]) {
      int cuteHandled = 0;
      CuteQAccessibleToolButtonCall19 cuteCall = reinterpret_cast<CuteQAccessibleToolButtonCall19>(taken[19]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QObject *>(cuteGiven);
    }
    return QAccessibleObject::object();
  }
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
  //  void QAccessibleObject::setText(QAccessible::Text t, const QString
  //      &text)
  void setText(QAccessible::Text t, const QString &text) override {
    if (taken[20]) {
      int cuteHandled = 0;
      CuteQAccessibleToolButtonCall20 cuteCall = reinterpret_cast<CuteQAccessibleToolButtonCall20>(taken[20]);
      cuteCall(this, static_cast<int>(t), &text, &cuteHandled);
      if (cuteHandled) return;
    }
    QAccessibleObject::setText(t, text);
  }
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
  //  QAccessibleInterface *QAccessibleObject::childAt(int x, int y) const
  QAccessibleInterface *childAt(int x, int y) const override {
    if (taken[21]) {
      int cuteHandled = 0;
      CuteQAccessibleToolButtonCall21 cuteCall = reinterpret_cast<CuteQAccessibleToolButtonCall21>(taken[21]);
      void * cuteGiven = cuteCall(this, x, y, &cuteHandled);
      if (cuteHandled) return static_cast<QAccessibleInterface *>(cuteGiven);
    }
    return QAccessibleObject::childAt(x, y);
  }
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
  //  void QAccessibleInterface::virtual_hook(int id, void *data)
  void virtual_hook(int id, void *data) override {
    if (taken[22]) {
      int cuteHandled = 0;
      CuteQAccessibleToolButtonCall22 cuteCall = reinterpret_cast<CuteQAccessibleToolButtonCall22>(taken[22]);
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
    if (taken[23]) {
      int cuteHandled = 0;
      CuteQAccessibleToolButtonCall23 cuteCall = reinterpret_cast<CuteQAccessibleToolButtonCall23>(taken[23]);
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
    if (taken[24]) {
      int cuteHandled = 0;
      CuteQAccessibleToolButtonCall24 cuteCall = reinterpret_cast<CuteQAccessibleToolButtonCall24>(taken[24]);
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

//  QAccessible::State QAccessibleToolButton::state() const
extern "C" Q_DECL_EXPORT
QAccessible::State *ritual_ZNK21QAccessibleToolButton5stateEv(
    const QAccessibleToolButton *self) {
  return new QAccessible::State(self->state());
}

//  QAccessible::Role QAccessibleToolButton::role() const
extern "C" Q_DECL_EXPORT
QAccessible::Role ritual_ZNK21QAccessibleToolButton4roleEv(
    const QAccessibleToolButton *self) {
  return self->role();
}

//  int QAccessibleToolButton::childCount() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK21QAccessibleToolButton10childCountEv(
    const QAccessibleToolButton *self) {
  return self->childCount();
}

//  QAccessibleInterface *QAccessibleToolButton::child(int index) const
extern "C" Q_DECL_EXPORT
QAccessibleInterface *ritual_ZNK21QAccessibleToolButton5childEi(
    const QAccessibleToolButton *self,
    int index) {
  return self->child(index);
}

//  QStringList QAccessibleToolButton::actionNames() const
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_ZNK21QAccessibleToolButton11actionNamesEv(
    const QAccessibleToolButton *self) {
  return new QList<QString>(self->actionNames());
}

//  void QAccessibleToolButton::doAction(const QString &actionName)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QAccessibleToolButton8doActionERK7QString(
    QAccessibleToolButton *self,
    const QString *actionName) {
  self->doAction(*actionName);
}

#if QT_CONFIG(accessibility)
#if QT_CONFIG(toolbutton)
//  QToolButton *QAccessibleToolButton::toolButton() const
extern "C" Q_DECL_EXPORT
QToolButton *ritual_ZNK21QAccessibleToolButton10toolButtonEv(
    const QAccessibleToolButton *self) {
  return self->toolButton();
}
#endif  // QT_CONFIG(toolbutton)
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
#if QT_CONFIG(toolbutton)
#if QT_CONFIG(menu)
//  bool QAccessibleToolButton::isSplitButton() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK21QAccessibleToolButton13isSplitButtonEv(
    const QAccessibleToolButton *self) {
  return self->isSplitButton();
}
#endif  // QT_CONFIG(menu)
#endif  // QT_CONFIG(toolbutton)
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(menu)
#if QT_CONFIG(accessibility)
#if QT_CONFIG(toolbutton)
//  QMenu *QAccessibleToolButton::menu() const
extern "C" Q_DECL_EXPORT
QMenu *ritual_ZNK21QAccessibleToolButton4menuEv(
    const QAccessibleToolButton *self) {
  return self->menu();
}
#endif  // QT_CONFIG(toolbutton)
#endif  // QT_CONFIG(accessibility)
#endif  // QT_CONFIG(menu)

//  a Python function taken by a CuteQAccessibleToolButton, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QAccessibleToolButton(
    QAccessibleToolButton *self,
    const char *key,
    void *call) {
  return static_cast<CuteQAccessibleToolButton *>(self)->take(key, call);
}

#if QT_CONFIG(accessibility)
#if QT_CONFIG(abstractbutton)
#if QT_CONFIG(toolbutton)
#if QT_CONFIG(menu)
//  QAccessible::State QAccessibleToolButton::state() const
extern "C" Q_DECL_EXPORT
QAccessible::State *ritual_own_ZNK21QAccessibleToolButton5stateEv(
    const QAccessibleToolButton *self) {
  return new QAccessible::State(self->QAccessibleToolButton::state());
}
#endif  // QT_CONFIG(menu)
#endif  // QT_CONFIG(toolbutton)
#endif  // QT_CONFIG(abstractbutton)
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
#if QT_CONFIG(toolbutton)
#if QT_CONFIG(menu)
//  QAccessible::Role QAccessibleToolButton::role() const
extern "C" Q_DECL_EXPORT
QAccessible::Role ritual_own_ZNK21QAccessibleToolButton4roleEv(
    const QAccessibleToolButton *self) {
  return self->QAccessibleToolButton::role();
}
#endif  // QT_CONFIG(menu)
#endif  // QT_CONFIG(toolbutton)
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
#if QT_CONFIG(toolbutton)
#if QT_CONFIG(menu)
//  int QAccessibleToolButton::childCount() const
extern "C" Q_DECL_EXPORT
int ritual_own_ZNK21QAccessibleToolButton10childCountEv(
    const QAccessibleToolButton *self) {
  return self->QAccessibleToolButton::childCount();
}
#endif  // QT_CONFIG(menu)
#endif  // QT_CONFIG(toolbutton)
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
#if QT_CONFIG(toolbutton)
#if QT_CONFIG(menu)
//  QAccessibleInterface *QAccessibleToolButton::child(int index) const
extern "C" Q_DECL_EXPORT
QAccessibleInterface *ritual_own_ZNK21QAccessibleToolButton5childEi(
    const QAccessibleToolButton *self,
    int index) {
  return self->QAccessibleToolButton::child(index);
}
#endif  // QT_CONFIG(menu)
#endif  // QT_CONFIG(toolbutton)
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
#if QT_CONFIG(abstractbutton)
#if QT_CONFIG(toolbutton)
//  void QAccessibleToolButton::doAction(const QString &actionName)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN21QAccessibleToolButton8doActionERK7QString(
    QAccessibleToolButton *self,
    const QString *actionName) {
  self->QAccessibleToolButton::doAction(*actionName);
}
#endif  // QT_CONFIG(toolbutton)
#endif  // QT_CONFIG(abstractbutton)
#endif  // QT_CONFIG(accessibility)

#endif  // QT_CONFIG(toolbutton)
#endif  // QT_CONFIG(accessibility)
#endif  // QT_CONFIG(accessibility)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
#if QT_CONFIG(toolbutton)

#if QT_CONFIG(accessibility)
#if QT_CONFIG(abstractbutton)
#if QT_CONFIG(toolbutton)
//  QStringList QAccessibleToolButton::actionNames() const
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_own_ZNK21QAccessibleToolButton11actionNamesEv(
    const QAccessibleToolButton *self) {
  return new QList<QString>(self->QAccessibleToolButton::actionNames());
}
#endif  // QT_CONFIG(toolbutton)
#endif  // QT_CONFIG(abstractbutton)
#endif  // QT_CONFIG(accessibility)

#endif  // QT_CONFIG(toolbutton)
#endif  // QT_CONFIG(accessibility)
#endif  // QT_CONFIG(accessibility)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
#if QT_CONFIG(toolbutton)

//  the QMetaType of QAccessibleToolButton, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QAccessibleToolButton() {
  return new QMetaType(QMetaType::fromType<QAccessibleToolButton>());
}

#endif  // QT_CONFIG(toolbutton)
#endif  // QT_CONFIG(accessibility)
#endif  // QT_CONFIG(accessibility)
