//  Written by dev_tooling.RitualGenerator from the records of
//  QtWidgets/6.12.0/QtWidgets/private/simplewidgets_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtGui/qtguiglobal.h>
#include <QtWidgets/qtwidgetsglobal.h>
#include <QtWidgets/private/qtwidgetsglobal_p.h>
#if QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
#if QT_CONFIG(abstractbutton)
#include <QtWidgets/private/qtwidgetsglobal_p.h>
#include <QtWidgets/QtWidgets>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtWidgets/private/simplewidgets_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtGui/qaccessible.h>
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

//  from src/widgets/accessible/simplewidgets.cpp, line 193, as _ZNK17QAccessibleButton4roleEv
#if QT_CONFIG(accessibility)
#if QT_CONFIG(abstractbutton)
inline QAccessible::Role QAccessibleButton::role() const
{
    QAbstractButton *ab = button();

#if QT_CONFIG(menu)
    if (QPushButton *pb = qobject_cast<QPushButton*>(ab)) {
        if (pb->menu())
            return QAccessible::ButtonMenu;
    }
#endif

    if (ab->isCheckable())
        return ab->autoExclusive() ? QAccessible::RadioButton : QAccessible::CheckBox;

    return QAccessible::Button;
}
#endif  // QT_CONFIG(abstractbutton)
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

//  from src/widgets/accessible/simplewidgets.cpp, line 101, as _ZNK17QAccessibleButton6buttonEv
#if QT_CONFIG(accessibility)
#if QT_CONFIG(abstractbutton)
inline QAbstractButton *QAccessibleButton::button() const
{
    return qobject_cast<QAbstractButton*>(object());
}
#endif  // QT_CONFIG(abstractbutton)
#endif  // QT_CONFIG(accessibility)
//  -----------------------------------------------------------------------

//  A QAccessibleButton that Python can take functions over in. Every QAccessibleButton
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if QT_CONFIG(accessibility)
#if QT_CONFIG(abstractbutton)
typedef QString * (*CuteQAccessibleButtonCall0)(const void *, int, int *);
#endif  // QT_CONFIG(abstractbutton)
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
#if QT_CONFIG(abstractbutton)
typedef const QAccessible::State * (*CuteQAccessibleButtonCall1)(const void *, int *);
#endif  // QT_CONFIG(abstractbutton)
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
#if QT_CONFIG(abstractbutton)
typedef const QRect * (*CuteQAccessibleButtonCall2)(const void *, int *);
#endif  // QT_CONFIG(abstractbutton)
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
#if QT_CONFIG(abstractbutton)
typedef int (*CuteQAccessibleButtonCall3)(const void *, int *);
#endif  // QT_CONFIG(abstractbutton)
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
#if QT_CONFIG(abstractbutton)
typedef const QList<QString> * (*CuteQAccessibleButtonCall4)(const void *, int *);
#endif  // QT_CONFIG(abstractbutton)
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
#if QT_CONFIG(abstractbutton)
typedef void (*CuteQAccessibleButtonCall5)(const void *, const QString *, int *);
#endif  // QT_CONFIG(abstractbutton)
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
#if QT_CONFIG(abstractbutton)
typedef const QList<QString> * (*CuteQAccessibleButtonCall6)(const void *, const QString *, int *);
#endif  // QT_CONFIG(abstractbutton)
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef void * (*CuteQAccessibleButtonCall7)(const void *, int, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef const QList<QAccessible::Attribute> * (*CuteQAccessibleButtonCall8)(const void *, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef const QVariant * (*CuteQAccessibleButtonCall9)(const void *, int, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef bool (*CuteQAccessibleButtonCall10)(const void *, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef void * (*CuteQAccessibleButtonCall11)(const void *, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef int (*CuteQAccessibleButtonCall12)(const void *, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef int (*CuteQAccessibleButtonCall13)(const void *, const QAccessibleInterface *, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef void * (*CuteQAccessibleButtonCall14)(const void *, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef void * (*CuteQAccessibleButtonCall15)(const void *, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef void * (*CuteQAccessibleButtonCall16)(const void *, int, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef const QColor * (*CuteQAccessibleButtonCall17)(const void *, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef const QColor * (*CuteQAccessibleButtonCall18)(const void *, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef void * (*CuteQAccessibleButtonCall19)(const void *, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef void (*CuteQAccessibleButtonCall20)(const void *, int, const QString *, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef void * (*CuteQAccessibleButtonCall21)(const void *, int, int, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef void (*CuteQAccessibleButtonCall22)(const void *, int, void *, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef QString * (*CuteQAccessibleButtonCall23)(const void *, const QString *, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef QString * (*CuteQAccessibleButtonCall24)(const void *, const QString *, int *);
#endif  // QT_CONFIG(accessibility)
class CuteQAccessibleButton : public QAccessibleButton {
public:
  using QAccessibleButton::QAccessibleButton;
  void *taken[25] = {};

  bool take(const char *key, void *call) {
#if QT_CONFIG(accessibility)
#if QT_CONFIG(abstractbutton)
    if (!std::strcmp(key, "_ZNK20QAccessibleInterface4textEN11QAccessible4TextE")) {
      taken[0] = call;
      return true;
    }
#endif  // QT_CONFIG(abstractbutton)
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
#if QT_CONFIG(abstractbutton)
    if (!std::strcmp(key, "_ZNK20QAccessibleInterface5stateEv")) {
      taken[1] = call;
      return true;
    }
#endif  // QT_CONFIG(abstractbutton)
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
#if QT_CONFIG(abstractbutton)
    if (!std::strcmp(key, "_ZNK20QAccessibleInterface4rectEv")) {
      taken[2] = call;
      return true;
    }
#endif  // QT_CONFIG(abstractbutton)
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
#if QT_CONFIG(abstractbutton)
    if (!std::strcmp(key, "_ZNK20QAccessibleInterface4roleEv")) {
      taken[3] = call;
      return true;
    }
#endif  // QT_CONFIG(abstractbutton)
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
#if QT_CONFIG(abstractbutton)
    if (!std::strcmp(key, "_ZNK26QAccessibleActionInterface11actionNamesEv")) {
      taken[4] = call;
      return true;
    }
#endif  // QT_CONFIG(abstractbutton)
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
#if QT_CONFIG(abstractbutton)
    if (!std::strcmp(key, "_ZN26QAccessibleActionInterface8doActionERK7QString")) {
      taken[5] = call;
      return true;
    }
#endif  // QT_CONFIG(abstractbutton)
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
#if QT_CONFIG(abstractbutton)
    if (!std::strcmp(key, "_ZNK26QAccessibleActionInterface20keyBindingsForActionERK7QString")) {
      taken[6] = call;
      return true;
    }
#endif  // QT_CONFIG(abstractbutton)
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZN20QAccessibleInterface14interface_castEN11QAccessible13InterfaceTypeE")) {
      taken[7] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZNK30QAccessibleAttributesInterface13attributeKeysEv")) {
      taken[8] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZNK30QAccessibleAttributesInterface14attributeValueEN11QAccessible9AttributeE")) {
      taken[9] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZNK20QAccessibleInterface7isValidEv")) {
      taken[10] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZNK20QAccessibleInterface6windowEv")) {
      taken[11] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZNK20QAccessibleInterface10childCountEv")) {
      taken[12] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZNK20QAccessibleInterface12indexOfChildEPKS_")) {
      taken[13] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZNK20QAccessibleInterface10focusChildEv")) {
      taken[14] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZNK20QAccessibleInterface6parentEv")) {
      taken[15] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZNK20QAccessibleInterface5childEi")) {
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
#if QT_CONFIG(abstractbutton)
  //  QString QAccessibleButton::text(QAccessible::Text t) const
  QString text(QAccessible::Text t) const override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQAccessibleButtonCall0 cuteCall = reinterpret_cast<CuteQAccessibleButtonCall0>(taken[0]);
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
  //  QAccessible::State QAccessibleButton::state() const
  QAccessible::State state() const override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQAccessibleButtonCall1 cuteCall = reinterpret_cast<CuteQAccessibleButtonCall1>(taken[1]);
      const QAccessible::State * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QAccessibleButton::state();
  }
#endif  // QT_CONFIG(abstractbutton)
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
#if QT_CONFIG(abstractbutton)
  //  QRect QAccessibleButton::rect() const
  QRect rect() const override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQAccessibleButtonCall2 cuteCall = reinterpret_cast<CuteQAccessibleButtonCall2>(taken[2]);
      const QRect * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QAccessibleButton::rect();
  }
#endif  // QT_CONFIG(abstractbutton)
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
#if QT_CONFIG(abstractbutton)
  //  QAccessible::Role QAccessibleButton::role() const
  QAccessible::Role role() const override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQAccessibleButtonCall3 cuteCall = reinterpret_cast<CuteQAccessibleButtonCall3>(taken[3]);
      int cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QAccessible::Role>(cuteGiven);
    }
    return QAccessibleButton::role();
  }
#endif  // QT_CONFIG(abstractbutton)
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
#if QT_CONFIG(abstractbutton)
  //  QStringList QAccessibleButton::actionNames() const
  QStringList actionNames() const override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteQAccessibleButtonCall4 cuteCall = reinterpret_cast<CuteQAccessibleButtonCall4>(taken[4]);
      const QList<QString> * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QAccessibleButton::actionNames();
  }
#endif  // QT_CONFIG(abstractbutton)
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
#if QT_CONFIG(abstractbutton)
  //  void QAccessibleButton::doAction(const QString &actionName)
  void doAction(const QString &actionName) override {
    if (taken[5]) {
      int cuteHandled = 0;
      CuteQAccessibleButtonCall5 cuteCall = reinterpret_cast<CuteQAccessibleButtonCall5>(taken[5]);
      cuteCall(this, &actionName, &cuteHandled);
      if (cuteHandled) return;
    }
    QAccessibleButton::doAction(actionName);
  }
#endif  // QT_CONFIG(abstractbutton)
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
#if QT_CONFIG(abstractbutton)
  //  QStringList QAccessibleButton::keyBindingsForAction(const QString
  //      &actionName) const
  QStringList keyBindingsForAction(
      const QString &actionName) const override {
    if (taken[6]) {
      int cuteHandled = 0;
      CuteQAccessibleButtonCall6 cuteCall = reinterpret_cast<CuteQAccessibleButtonCall6>(taken[6]);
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
    if (taken[7]) {
      int cuteHandled = 0;
      CuteQAccessibleButtonCall7 cuteCall = reinterpret_cast<CuteQAccessibleButtonCall7>(taken[7]);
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
    if (taken[8]) {
      int cuteHandled = 0;
      CuteQAccessibleButtonCall8 cuteCall = reinterpret_cast<CuteQAccessibleButtonCall8>(taken[8]);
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
    if (taken[9]) {
      int cuteHandled = 0;
      CuteQAccessibleButtonCall9 cuteCall = reinterpret_cast<CuteQAccessibleButtonCall9>(taken[9]);
      const QVariant * cuteGiven = cuteCall(this, static_cast<int>(key), &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QAccessibleWidgetV2::attributeValue(key);
  }
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
  //  bool QAccessibleWidget::isValid() const
  bool isValid() const override {
    if (taken[10]) {
      int cuteHandled = 0;
      CuteQAccessibleButtonCall10 cuteCall = reinterpret_cast<CuteQAccessibleButtonCall10>(taken[10]);
      bool cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QAccessibleWidget::isValid();
  }
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
  //  QWindow *QAccessibleWidget::window() const
  QWindow *window() const override {
    if (taken[11]) {
      int cuteHandled = 0;
      CuteQAccessibleButtonCall11 cuteCall = reinterpret_cast<CuteQAccessibleButtonCall11>(taken[11]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QWindow *>(cuteGiven);
    }
    return QAccessibleWidget::window();
  }
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
  //  int QAccessibleWidget::childCount() const
  int childCount() const override {
    if (taken[12]) {
      int cuteHandled = 0;
      CuteQAccessibleButtonCall12 cuteCall = reinterpret_cast<CuteQAccessibleButtonCall12>(taken[12]);
      int cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QAccessibleWidget::childCount();
  }
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
  //  int QAccessibleWidget::indexOfChild(const QAccessibleInterface
  //      *child) const
  int indexOfChild(const QAccessibleInterface *child) const override {
    if (taken[13]) {
      int cuteHandled = 0;
      CuteQAccessibleButtonCall13 cuteCall = reinterpret_cast<CuteQAccessibleButtonCall13>(taken[13]);
      int cuteGiven = cuteCall(this, child, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QAccessibleWidget::indexOfChild(child);
  }
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
  //  QAccessibleInterface *QAccessibleWidget::focusChild() const
  QAccessibleInterface *focusChild() const override {
    if (taken[14]) {
      int cuteHandled = 0;
      CuteQAccessibleButtonCall14 cuteCall = reinterpret_cast<CuteQAccessibleButtonCall14>(taken[14]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QAccessibleInterface *>(cuteGiven);
    }
    return QAccessibleWidget::focusChild();
  }
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
  //  QAccessibleInterface *QAccessibleWidget::parent() const
  QAccessibleInterface *parent() const override {
    if (taken[15]) {
      int cuteHandled = 0;
      CuteQAccessibleButtonCall15 cuteCall = reinterpret_cast<CuteQAccessibleButtonCall15>(taken[15]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QAccessibleInterface *>(cuteGiven);
    }
    return QAccessibleWidget::parent();
  }
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
  //  QAccessibleInterface *QAccessibleWidget::child(int index) const
  QAccessibleInterface *child(int index) const override {
    if (taken[16]) {
      int cuteHandled = 0;
      CuteQAccessibleButtonCall16 cuteCall = reinterpret_cast<CuteQAccessibleButtonCall16>(taken[16]);
      void * cuteGiven = cuteCall(this, index, &cuteHandled);
      if (cuteHandled) return static_cast<QAccessibleInterface *>(cuteGiven);
    }
    return QAccessibleWidget::child(index);
  }
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
  //  QColor QAccessibleWidget::foregroundColor() const
  QColor foregroundColor() const override {
    if (taken[17]) {
      int cuteHandled = 0;
      CuteQAccessibleButtonCall17 cuteCall = reinterpret_cast<CuteQAccessibleButtonCall17>(taken[17]);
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
      CuteQAccessibleButtonCall18 cuteCall = reinterpret_cast<CuteQAccessibleButtonCall18>(taken[18]);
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
      CuteQAccessibleButtonCall19 cuteCall = reinterpret_cast<CuteQAccessibleButtonCall19>(taken[19]);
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
      CuteQAccessibleButtonCall20 cuteCall = reinterpret_cast<CuteQAccessibleButtonCall20>(taken[20]);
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
      CuteQAccessibleButtonCall21 cuteCall = reinterpret_cast<CuteQAccessibleButtonCall21>(taken[21]);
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
      CuteQAccessibleButtonCall22 cuteCall = reinterpret_cast<CuteQAccessibleButtonCall22>(taken[22]);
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
      CuteQAccessibleButtonCall23 cuteCall = reinterpret_cast<CuteQAccessibleButtonCall23>(taken[23]);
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
      CuteQAccessibleButtonCall24 cuteCall = reinterpret_cast<CuteQAccessibleButtonCall24>(taken[24]);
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

//  QString QAccessibleButton::tr(const char *sourceText, const char
//      *disambiguation, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN17QAccessibleButton2trEPKcS1_i(
    const char *sourceText,
    const char *disambiguation,
    int n) {
  return new QString(QAccessibleButton::tr(sourceText, disambiguation, n));
}

//  QString QAccessibleButton::text(QAccessible::Text t) const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK17QAccessibleButton4textEN11QAccessible4TextE(
    const QAccessibleButton *self,
    QAccessible::Text t) {
  return new QString(self->text(t));
}

//  QAccessible::State QAccessibleButton::state() const
extern "C" Q_DECL_EXPORT
QAccessible::State *ritual_ZNK17QAccessibleButton5stateEv(
    const QAccessibleButton *self) {
  return new QAccessible::State(self->state());
}

//  QRect QAccessibleButton::rect() const
extern "C" Q_DECL_EXPORT
QRect *ritual_ZNK17QAccessibleButton4rectEv(const QAccessibleButton *self) {
  return new QRect(self->rect());
}

//  QAccessible::Role QAccessibleButton::role() const
extern "C" Q_DECL_EXPORT
QAccessible::Role ritual_ZNK17QAccessibleButton4roleEv(
    const QAccessibleButton *self) {
  return self->role();
}

//  QStringList QAccessibleButton::actionNames() const
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_ZNK17QAccessibleButton11actionNamesEv(
    const QAccessibleButton *self) {
  return new QList<QString>(self->actionNames());
}

//  void QAccessibleButton::doAction(const QString &actionName)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QAccessibleButton8doActionERK7QString(
    QAccessibleButton *self,
    const QString *actionName) {
  self->doAction(*actionName);
}

//  QStringList QAccessibleButton::keyBindingsForAction(const QString
//      &actionName) const
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_ZNK17QAccessibleButton20keyBindingsForActionERK7QString(
    const QAccessibleButton *self,
    const QString *actionName) {
  return new QList<QString>(self->keyBindingsForAction(*actionName));
}

#if QT_CONFIG(accessibility)
#if QT_CONFIG(abstractbutton)
//  QAbstractButton *QAccessibleButton::button() const
extern "C" Q_DECL_EXPORT
QAbstractButton *ritual_ZNK17QAccessibleButton6buttonEv(
    const QAccessibleButton *self) {
  return self->button();
}
#endif  // QT_CONFIG(abstractbutton)
#endif  // QT_CONFIG(accessibility)

//  a Python function taken by a CuteQAccessibleButton, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QAccessibleButton(
    QAccessibleButton *self,
    const char *key,
    void *call) {
  return static_cast<CuteQAccessibleButton *>(self)->take(key, call);
}

#if QT_CONFIG(accessibility)
#if QT_CONFIG(abstractbutton)
//  QAccessible::State QAccessibleButton::state() const
extern "C" Q_DECL_EXPORT
QAccessible::State *ritual_own_ZNK17QAccessibleButton5stateEv(
    const QAccessibleButton *self) {
  return new QAccessible::State(self->QAccessibleButton::state());
}
#endif  // QT_CONFIG(abstractbutton)
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
#if QT_CONFIG(abstractbutton)
//  QRect QAccessibleButton::rect() const
extern "C" Q_DECL_EXPORT
QRect *ritual_own_ZNK17QAccessibleButton4rectEv(
    const QAccessibleButton *self) {
  return new QRect(self->QAccessibleButton::rect());
}
#endif  // QT_CONFIG(abstractbutton)
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
#if QT_CONFIG(abstractbutton)
//  QAccessible::Role QAccessibleButton::role() const
extern "C" Q_DECL_EXPORT
QAccessible::Role ritual_own_ZNK17QAccessibleButton4roleEv(
    const QAccessibleButton *self) {
  return self->QAccessibleButton::role();
}
#endif  // QT_CONFIG(abstractbutton)
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
#if QT_CONFIG(abstractbutton)
//  void QAccessibleButton::doAction(const QString &actionName)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN17QAccessibleButton8doActionERK7QString(
    QAccessibleButton *self,
    const QString *actionName) {
  self->QAccessibleButton::doAction(*actionName);
}
#endif  // QT_CONFIG(abstractbutton)
#endif  // QT_CONFIG(accessibility)

#endif  // QT_CONFIG(abstractbutton)
#endif  // QT_CONFIG(accessibility)
#endif  // QT_CONFIG(accessibility)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
#if QT_CONFIG(abstractbutton)

#if QT_CONFIG(accessibility)
#if QT_CONFIG(abstractbutton)
//  QStringList QAccessibleButton::actionNames() const
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_own_ZNK17QAccessibleButton11actionNamesEv(
    const QAccessibleButton *self) {
  return new QList<QString>(self->QAccessibleButton::actionNames());
}
#endif  // QT_CONFIG(abstractbutton)
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
#if QT_CONFIG(abstractbutton)
//  QStringList QAccessibleButton::keyBindingsForAction(const QString
//      &actionName) const
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_own_ZNK17QAccessibleButton20keyBindingsForActionERK7QString(
    const QAccessibleButton *self,
    const QString *actionName) {
  return new QList<QString>(
      self->QAccessibleButton::keyBindingsForAction(
          *actionName));
}
#endif  // QT_CONFIG(abstractbutton)
#endif  // QT_CONFIG(accessibility)

#endif  // QT_CONFIG(abstractbutton)
#endif  // QT_CONFIG(accessibility)
#endif  // QT_CONFIG(accessibility)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
#if QT_CONFIG(abstractbutton)

//  the QMetaType of QAccessibleButton, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QAccessibleButton() {
  return new QMetaType(QMetaType::fromType<QAccessibleButton>());
}

#endif  // QT_CONFIG(abstractbutton)
#endif  // QT_CONFIG(accessibility)
#endif  // QT_CONFIG(accessibility)
