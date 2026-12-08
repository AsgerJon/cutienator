//  Written by dev_tooling.RitualGenerator from the records of
//  QtWidgets/6.12.0/QtWidgets/private/complexwidgets_p.h, Qt 6.12.0. Edited
//  by hand on 2026-11-27: code taken from Qt's source no longer stands under
//  defined(Q_OS_LINUX), which Qt does not write there; its rituals no longer
//  stand under defined(Q_OS_LINUX), as the code taken from Qt they call no
//  longer does. Kept as it is when the generator runs again.
#include <QtGui/qtguiglobal.h>
#include <QtWidgets/qtwidgetsglobal.h>
#include <QtWidgets/private/qtwidgetsglobal_p.h>
#if QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
#if QT_CONFIG(combobox)
#include <QtWidgets/private/qtwidgetsglobal_p.h>
#include <QtWidgets/QtWidgets>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtWidgets/private/complexwidgets_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#if QT_CONFIG(accessibility)
#include <QtGui/qaccessible.h>
#endif
#include <QtCore/qvariant.h>
#include <QtCore/qrect.h>
#include <QtGui/qcolor.h>
#include <QtCore/qlist.h>
#include <cstring>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtWidgets/private/complexwidgets_p.h>
#include <QtGui/qaccessible.h>
#include <QtWidgets/qapplication.h>
#include <QtGui/qevent.h>
#if QT_CONFIG(itemviews)
#include <QtWidgets/qheaderview.h>
#endif
#if QT_CONFIG(tabbar)
#include <QtWidgets/qtabbar.h>
#include <QtWidgets/private/qtabbar_p.h>
#endif
#if QT_CONFIG(combobox)
#include <QtWidgets/qcombobox.h>
#endif
#if QT_CONFIG(lineedit)
#include <QtWidgets/qlineedit.h>
#endif
#include <QtWidgets/qstyle.h>
#include <QtWidgets/qstyleoption.h>
#if QT_CONFIG(tooltip)
#include <QtWidgets/qtooltip.h>
#endif
#if QT_CONFIG(whatsthis)
#include <QtWidgets/qwhatsthis.h>
#endif
#include <QtWidgets/QAbstractScrollArea>
#if QT_CONFIG(scrollarea)
#include <QtWidgets/QScrollArea>
#endif
#if QT_CONFIG(scrollbar)
#include <QtWidgets/QScrollBar>
#endif
#include <QtCore/QDebug>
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

using namespace Qt::StringLiterals;

//  from src/widgets/accessible/complexwidgets.cpp, line 341, as _ZN19QAccessibleComboBoxC1EP7QWidget
#if QT_CONFIG(accessibility)
#if QT_CONFIG(combobox)
inline QAccessibleComboBox::QAccessibleComboBox(QWidget *w)
: QAccessibleWidgetV2(w, QAccessible::ComboBox)
{
    Q_ASSERT(comboBox());
}
#endif  // QT_CONFIG(combobox)
#endif  // QT_CONFIG(accessibility)

//  from src/widgets/accessible/complexwidgets.cpp, line 369, as _ZNK19QAccessibleComboBox10childCountEv
#if QT_CONFIG(accessibility)
#if QT_CONFIG(combobox)
inline int QAccessibleComboBox::childCount() const
{
    // list and text edit
    if (QComboBox *cBox = comboBox())
        return (cBox->isEditable()) ? 2 : 1;
    return 0;
}
#endif  // QT_CONFIG(combobox)
#endif  // QT_CONFIG(accessibility)

//  from src/widgets/accessible/complexwidgets.cpp, line 377, as _ZNK19QAccessibleComboBox7childAtEii
#if QT_CONFIG(accessibility)
#if QT_CONFIG(combobox)
inline QAccessibleInterface *QAccessibleComboBox::childAt(int x, int y) const
{
    if (QComboBox *cBox = comboBox()) {
        if (cBox->isEditable() && cBox->lineEdit()->rect().contains(x, y))
            return child(1);
    }
    return nullptr;
}
#endif  // QT_CONFIG(combobox)
#endif  // QT_CONFIG(accessibility)

//  from src/widgets/accessible/complexwidgets.cpp, line 386, as _ZNK19QAccessibleComboBox12indexOfChildEPK20QAccessibleInterface
#if QT_CONFIG(accessibility)
#if QT_CONFIG(combobox)
inline int QAccessibleComboBox::indexOfChild(const QAccessibleInterface *child) const
{
    if (QComboBox *cBox = comboBox()) {
        if (cBox->view() == child->object())
            return 0;
        if (cBox->isEditable() && cBox->lineEdit() == child->object())
            return 1;
    }
    return -1;
}
#endif  // QT_CONFIG(combobox)
#endif  // QT_CONFIG(accessibility)

//  from src/widgets/accessible/complexwidgets.cpp, line 355, as _ZNK19QAccessibleComboBox5childEi
#if QT_CONFIG(accessibility)
#if QT_CONFIG(combobox)
inline QAccessibleInterface *QAccessibleComboBox::child(int index) const
{
    if (QComboBox *cBox = comboBox()) {
        if (index == 0) {
            QAbstractItemView *view = cBox->view();
            //QWidget *parent = view ? view->parentWidget() : 0;
            return QAccessible::queryAccessibleInterface(view);
        } else if (index == 1 && cBox->isEditable()) {
            return QAccessible::queryAccessibleInterface(cBox->lineEdit());
        }
    }
    return nullptr;
}
#endif  // QT_CONFIG(combobox)
#endif  // QT_CONFIG(accessibility)

//  from src/widgets/accessible/complexwidgets.cpp, line 397, as _ZNK19QAccessibleComboBox10focusChildEv
#if QT_CONFIG(accessibility)
#if QT_CONFIG(combobox)
inline QAccessibleInterface *QAccessibleComboBox::focusChild() const
{
    // The editable combobox is the focus proxy of its lineedit, so the
    // lineedit itself never gets focus. But it is the accessible focus
    // child of an editable combobox.
    if (QComboBox *cBox = comboBox()) {
        if (cBox->isEditable())
            return child(1);
    }
    return nullptr;
}
#endif  // QT_CONFIG(combobox)
#endif  // QT_CONFIG(accessibility)

//  from src/widgets/accessible/complexwidgets.cpp, line 410, as _ZNK19QAccessibleComboBox4textEN11QAccessible4TextE
#if QT_CONFIG(accessibility)
#if QT_CONFIG(combobox)
inline QString QAccessibleComboBox::text(QAccessible::Text t) const
{
    QString str;
    if (QComboBox *cBox = comboBox()) {
        switch (t) {
        case QAccessible::Name:
#ifndef Q_OS_UNIX // on Linux we use relations for this, name is text (fall through to Value)
        str = QAccessibleWidgetV2::text(t);
        break;
#endif
        case QAccessible::Value:
            if (cBox->isEditable())
                str = cBox->lineEdit()->text();
            else
                str = cBox->currentText();
            break;
#ifndef QT_NO_SHORTCUT
        case QAccessible::Accelerator:
            str = QKeySequence(Qt::Key_Down).toString(QKeySequence::NativeText);
            break;
#endif
        default:
            break;
        }
        if (str.isEmpty())
            str = QAccessibleWidgetV2::text(t);
    }
    return str;
}
#endif  // QT_CONFIG(combobox)
#endif  // QT_CONFIG(accessibility)

//  from src/widgets/accessible/complexwidgets.cpp, line 440, as _ZNK19QAccessibleComboBox5stateEv
#if QT_CONFIG(accessibility)
#if QT_CONFIG(combobox)
inline QAccessible::State QAccessibleComboBox::state() const
{
    QAccessible::State s = QAccessibleWidgetV2::state();

    if (QComboBox *cBox = comboBox()) {
        s.expandable = true;
        s.expanded = isValid() && cBox->view() && cBox->view()->isVisible();
        s.editable = cBox->isEditable();
    }
    return s;
}
#endif  // QT_CONFIG(combobox)
#endif  // QT_CONFIG(accessibility)

//  from src/widgets/accessible/complexwidgets.cpp, line 452, as _ZNK19QAccessibleComboBox11actionNamesEv
#if QT_CONFIG(accessibility)
#if QT_CONFIG(combobox)
inline QStringList QAccessibleComboBox::actionNames() const
{
    return QStringList() << showMenuAction() << pressAction();
}
#endif  // QT_CONFIG(combobox)
#endif  // QT_CONFIG(accessibility)

//  from src/widgets/accessible/complexwidgets.cpp, line 457, as _ZNK19QAccessibleComboBox26localizedActionDescriptionERK7QString
#if QT_CONFIG(accessibility)
#if QT_CONFIG(combobox)
inline QString QAccessibleComboBox::localizedActionDescription(const QString &actionName) const
{
    if (actionName == showMenuAction() || actionName == pressAction())
        return QComboBox::tr("Open the combo box selection popup");
    return QString();
}
#endif  // QT_CONFIG(combobox)
#endif  // QT_CONFIG(accessibility)

//  from src/widgets/accessible/complexwidgets.cpp, line 464, as _ZN19QAccessibleComboBox8doActionERK7QString
#if QT_CONFIG(accessibility)
#if QT_CONFIG(combobox)
inline void QAccessibleComboBox::doAction(const QString &actionName)
{
    if (QComboBox *cBox = comboBox()) {
        if (actionName == showMenuAction() || actionName == pressAction()) {
            if (cBox->view()->isVisible()) {
#if defined(Q_OS_ANDROID)
                const auto list = child(0)->tableInterface();
                if (list && list->selectedRowCount() > 0) {
                    cBox->setCurrentIndex(list->selectedRows().at(0));
                }
                cBox->setFocus();
#endif
                cBox->hidePopup();
            } else {
                cBox->showPopup();
#if defined(Q_OS_ANDROID)
                const auto list = child(0)->tableInterface();
                if (list && list->selectedRowCount() > 0) {
                    auto selectedCells = list->selectedCells();
                    QAccessibleEvent ev(selectedCells.at(0),QAccessible::Focus);
                    QAccessible::updateAccessibility(&ev);
                }
#endif
            }
        }
    }
}
#endif  // QT_CONFIG(combobox)
#endif  // QT_CONFIG(accessibility)

//  from src/widgets/accessible/complexwidgets.cpp, line 492, as _ZNK19QAccessibleComboBox20keyBindingsForActionERK7QString
#if QT_CONFIG(accessibility)
#if QT_CONFIG(combobox)
inline QStringList QAccessibleComboBox::keyBindingsForAction(const QString &/*actionName*/) const
{
    return QStringList();
}
#endif  // QT_CONFIG(combobox)
#endif  // QT_CONFIG(accessibility)

//  from src/widgets/accessible/complexwidgets.cpp, line 350, as _ZNK19QAccessibleComboBox8comboBoxEv
#if QT_CONFIG(accessibility)
#if QT_CONFIG(combobox)
inline QComboBox *QAccessibleComboBox::comboBox() const
{
    return qobject_cast<QComboBox *>(object());
}
#endif  // QT_CONFIG(combobox)
#endif  // QT_CONFIG(accessibility)
//  -----------------------------------------------------------------------

//  A QAccessibleComboBox that Python can take functions over in. Every QAccessibleComboBox
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if QT_CONFIG(accessibility)
#if QT_CONFIG(combobox)
typedef int (*CuteQAccessibleComboBoxCall0)(const void *, int *);
#endif  // QT_CONFIG(combobox)
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
#if QT_CONFIG(combobox)
typedef void * (*CuteQAccessibleComboBoxCall1)(const void *, int, int, int *);
#endif  // QT_CONFIG(combobox)
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
#if QT_CONFIG(combobox)
typedef int (*CuteQAccessibleComboBoxCall2)(const void *, const QAccessibleInterface *, int *);
#endif  // QT_CONFIG(combobox)
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
#if QT_CONFIG(combobox)
typedef void * (*CuteQAccessibleComboBoxCall3)(const void *, int, int *);
#endif  // QT_CONFIG(combobox)
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
#if QT_CONFIG(combobox)
typedef void * (*CuteQAccessibleComboBoxCall4)(const void *, int *);
#endif  // QT_CONFIG(combobox)
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
#if QT_CONFIG(combobox)
typedef QString * (*CuteQAccessibleComboBoxCall5)(const void *, int, int *);
#endif  // QT_CONFIG(combobox)
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
#if QT_CONFIG(combobox)
typedef const QAccessible::State * (*CuteQAccessibleComboBoxCall6)(const void *, int *);
#endif  // QT_CONFIG(combobox)
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
#if QT_CONFIG(combobox)
typedef const QList<QString> * (*CuteQAccessibleComboBoxCall7)(const void *, int *);
#endif  // QT_CONFIG(combobox)
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
#if QT_CONFIG(combobox)
typedef QString * (*CuteQAccessibleComboBoxCall8)(const void *, const QString *, int *);
#endif  // QT_CONFIG(combobox)
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
#if QT_CONFIG(combobox)
typedef void (*CuteQAccessibleComboBoxCall9)(const void *, const QString *, int *);
#endif  // QT_CONFIG(combobox)
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
#if QT_CONFIG(combobox)
typedef const QList<QString> * (*CuteQAccessibleComboBoxCall10)(const void *, const QString *, int *);
#endif  // QT_CONFIG(combobox)
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef void * (*CuteQAccessibleComboBoxCall11)(const void *, int, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef const QList<QAccessible::Attribute> * (*CuteQAccessibleComboBoxCall12)(const void *, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef const QVariant * (*CuteQAccessibleComboBoxCall13)(const void *, int, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef bool (*CuteQAccessibleComboBoxCall14)(const void *, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef void * (*CuteQAccessibleComboBoxCall15)(const void *, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef const QRect * (*CuteQAccessibleComboBoxCall16)(const void *, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef void * (*CuteQAccessibleComboBoxCall17)(const void *, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef int (*CuteQAccessibleComboBoxCall18)(const void *, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef const QColor * (*CuteQAccessibleComboBoxCall19)(const void *, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef const QColor * (*CuteQAccessibleComboBoxCall20)(const void *, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef void * (*CuteQAccessibleComboBoxCall21)(const void *, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef void (*CuteQAccessibleComboBoxCall22)(const void *, int, const QString *, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef void (*CuteQAccessibleComboBoxCall23)(const void *, int, void *, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef QString * (*CuteQAccessibleComboBoxCall24)(const void *, const QString *, int *);
#endif  // QT_CONFIG(accessibility)
class CuteQAccessibleComboBox : public QAccessibleComboBox {
public:
  using QAccessibleComboBox::QAccessibleComboBox;
  void *taken[25] = {};

  bool take(const char *key, void *call) {
#if QT_CONFIG(accessibility)
#if QT_CONFIG(combobox)
    if (!std::strcmp(key, "_ZNK20QAccessibleInterface10childCountEv")) {
      taken[0] = call;
      return true;
    }
#endif  // QT_CONFIG(combobox)
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
#if QT_CONFIG(combobox)
    if (!std::strcmp(key, "_ZNK20QAccessibleInterface7childAtEii")) {
      taken[1] = call;
      return true;
    }
#endif  // QT_CONFIG(combobox)
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
#if QT_CONFIG(combobox)
    if (!std::strcmp(key, "_ZNK20QAccessibleInterface12indexOfChildEPKS_")) {
      taken[2] = call;
      return true;
    }
#endif  // QT_CONFIG(combobox)
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
#if QT_CONFIG(combobox)
    if (!std::strcmp(key, "_ZNK20QAccessibleInterface5childEi")) {
      taken[3] = call;
      return true;
    }
#endif  // QT_CONFIG(combobox)
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
#if QT_CONFIG(combobox)
    if (!std::strcmp(key, "_ZNK20QAccessibleInterface10focusChildEv")) {
      taken[4] = call;
      return true;
    }
#endif  // QT_CONFIG(combobox)
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
#if QT_CONFIG(combobox)
    if (!std::strcmp(key, "_ZNK20QAccessibleInterface4textEN11QAccessible4TextE")) {
      taken[5] = call;
      return true;
    }
#endif  // QT_CONFIG(combobox)
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
#if QT_CONFIG(combobox)
    if (!std::strcmp(key, "_ZNK20QAccessibleInterface5stateEv")) {
      taken[6] = call;
      return true;
    }
#endif  // QT_CONFIG(combobox)
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
#if QT_CONFIG(combobox)
    if (!std::strcmp(key, "_ZNK26QAccessibleActionInterface11actionNamesEv")) {
      taken[7] = call;
      return true;
    }
#endif  // QT_CONFIG(combobox)
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
#if QT_CONFIG(combobox)
    if (!std::strcmp(key, "_ZNK26QAccessibleActionInterface26localizedActionDescriptionERK7QString")) {
      taken[8] = call;
      return true;
    }
#endif  // QT_CONFIG(combobox)
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
#if QT_CONFIG(combobox)
    if (!std::strcmp(key, "_ZN26QAccessibleActionInterface8doActionERK7QString")) {
      taken[9] = call;
      return true;
    }
#endif  // QT_CONFIG(combobox)
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
#if QT_CONFIG(combobox)
    if (!std::strcmp(key, "_ZNK26QAccessibleActionInterface20keyBindingsForActionERK7QString")) {
      taken[10] = call;
      return true;
    }
#endif  // QT_CONFIG(combobox)
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZN20QAccessibleInterface14interface_castEN11QAccessible13InterfaceTypeE")) {
      taken[11] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZNK30QAccessibleAttributesInterface13attributeKeysEv")) {
      taken[12] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZNK30QAccessibleAttributesInterface14attributeValueEN11QAccessible9AttributeE")) {
      taken[13] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZNK20QAccessibleInterface7isValidEv")) {
      taken[14] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZNK20QAccessibleInterface6windowEv")) {
      taken[15] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZNK20QAccessibleInterface4rectEv")) {
      taken[16] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZNK20QAccessibleInterface6parentEv")) {
      taken[17] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZNK20QAccessibleInterface4roleEv")) {
      taken[18] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZNK20QAccessibleInterface15foregroundColorEv")) {
      taken[19] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZNK20QAccessibleInterface15backgroundColorEv")) {
      taken[20] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZNK20QAccessibleInterface6objectEv")) {
      taken[21] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZN20QAccessibleInterface7setTextEN11QAccessible4TextERK7QString")) {
      taken[22] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZN20QAccessibleInterface12virtual_hookEiPv")) {
      taken[23] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZNK26QAccessibleActionInterface19localizedActionNameERK7QString")) {
      taken[24] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
    return false;
  }

#if QT_CONFIG(accessibility)
#if QT_CONFIG(combobox)
  //  int QAccessibleComboBox::childCount() const
  int childCount() const override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQAccessibleComboBoxCall0 cuteCall = reinterpret_cast<CuteQAccessibleComboBoxCall0>(taken[0]);
      int cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QAccessibleComboBox::childCount();
  }
#endif  // QT_CONFIG(combobox)
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
#if QT_CONFIG(combobox)
  //  QAccessibleInterface *QAccessibleComboBox::childAt(int x, int y)
  //      const
  QAccessibleInterface *childAt(int x, int y) const override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQAccessibleComboBoxCall1 cuteCall = reinterpret_cast<CuteQAccessibleComboBoxCall1>(taken[1]);
      void * cuteGiven = cuteCall(this, x, y, &cuteHandled);
      if (cuteHandled) return static_cast<QAccessibleInterface *>(cuteGiven);
    }
    return QAccessibleComboBox::childAt(x, y);
  }
#endif  // QT_CONFIG(combobox)
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
#if QT_CONFIG(combobox)
  //  int QAccessibleComboBox::indexOfChild(const QAccessibleInterface
  //      *child) const
  int indexOfChild(const QAccessibleInterface *child) const override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQAccessibleComboBoxCall2 cuteCall = reinterpret_cast<CuteQAccessibleComboBoxCall2>(taken[2]);
      int cuteGiven = cuteCall(this, child, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QAccessibleComboBox::indexOfChild(child);
  }
#endif  // QT_CONFIG(combobox)
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
#if QT_CONFIG(combobox)
  //  QAccessibleInterface *QAccessibleComboBox::child(int index) const
  QAccessibleInterface *child(int index) const override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQAccessibleComboBoxCall3 cuteCall = reinterpret_cast<CuteQAccessibleComboBoxCall3>(taken[3]);
      void * cuteGiven = cuteCall(this, index, &cuteHandled);
      if (cuteHandled) return static_cast<QAccessibleInterface *>(cuteGiven);
    }
    return QAccessibleComboBox::child(index);
  }
#endif  // QT_CONFIG(combobox)
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
#if QT_CONFIG(combobox)
  //  QAccessibleInterface *QAccessibleComboBox::focusChild() const
  QAccessibleInterface *focusChild() const override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteQAccessibleComboBoxCall4 cuteCall = reinterpret_cast<CuteQAccessibleComboBoxCall4>(taken[4]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QAccessibleInterface *>(cuteGiven);
    }
    return QAccessibleComboBox::focusChild();
  }
#endif  // QT_CONFIG(combobox)
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
#if QT_CONFIG(combobox)
  //  QString QAccessibleComboBox::text(QAccessible::Text t) const
  QString text(QAccessible::Text t) const override {
    if (taken[5]) {
      int cuteHandled = 0;
      CuteQAccessibleComboBoxCall5 cuteCall = reinterpret_cast<CuteQAccessibleComboBoxCall5>(taken[5]);
      QString * cuteGiven = cuteCall(this, static_cast<int>(t), &cuteHandled);
      if (cuteHandled && cuteGiven) {
        QString cuteBack(*cuteGiven);
        delete cuteGiven;
        return cuteBack;
      }
    }
    return QAccessibleComboBox::text(t);
  }
#endif  // QT_CONFIG(combobox)
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
#if QT_CONFIG(combobox)
  //  QAccessible::State QAccessibleComboBox::state() const
  QAccessible::State state() const override {
    if (taken[6]) {
      int cuteHandled = 0;
      CuteQAccessibleComboBoxCall6 cuteCall = reinterpret_cast<CuteQAccessibleComboBoxCall6>(taken[6]);
      const QAccessible::State * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QAccessibleComboBox::state();
  }
#endif  // QT_CONFIG(combobox)
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
#if QT_CONFIG(combobox)
  //  QStringList QAccessibleComboBox::actionNames() const
  QStringList actionNames() const override {
    if (taken[7]) {
      int cuteHandled = 0;
      CuteQAccessibleComboBoxCall7 cuteCall = reinterpret_cast<CuteQAccessibleComboBoxCall7>(taken[7]);
      const QList<QString> * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QAccessibleComboBox::actionNames();
  }
#endif  // QT_CONFIG(combobox)
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
#if QT_CONFIG(combobox)
  //  QString QAccessibleComboBox::localizedActionDescription(const QString
  //      &actionName) const
  QString localizedActionDescription(
      const QString &actionName) const override {
    if (taken[8]) {
      int cuteHandled = 0;
      CuteQAccessibleComboBoxCall8 cuteCall = reinterpret_cast<CuteQAccessibleComboBoxCall8>(taken[8]);
      QString * cuteGiven = cuteCall(this, &actionName, &cuteHandled);
      if (cuteHandled && cuteGiven) {
        QString cuteBack(*cuteGiven);
        delete cuteGiven;
        return cuteBack;
      }
    }
    return QAccessibleComboBox::localizedActionDescription(actionName);
  }
#endif  // QT_CONFIG(combobox)
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
#if QT_CONFIG(combobox)
  //  void QAccessibleComboBox::doAction(const QString &actionName)
  void doAction(const QString &actionName) override {
    if (taken[9]) {
      int cuteHandled = 0;
      CuteQAccessibleComboBoxCall9 cuteCall = reinterpret_cast<CuteQAccessibleComboBoxCall9>(taken[9]);
      cuteCall(this, &actionName, &cuteHandled);
      if (cuteHandled) return;
    }
    QAccessibleComboBox::doAction(actionName);
  }
#endif  // QT_CONFIG(combobox)
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
#if QT_CONFIG(combobox)
  //  QStringList QAccessibleComboBox::keyBindingsForAction(const QString
  //      &actionName) const
  QStringList keyBindingsForAction(
      const QString &actionName) const override {
    if (taken[10]) {
      int cuteHandled = 0;
      CuteQAccessibleComboBoxCall10 cuteCall = reinterpret_cast<CuteQAccessibleComboBoxCall10>(taken[10]);
      const QList<QString> * cuteGiven = cuteCall(this, &actionName, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QAccessibleComboBox::keyBindingsForAction(actionName);
  }
#endif  // QT_CONFIG(combobox)
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
  //  void *QAccessibleWidgetV2::interface_cast(QAccessible::InterfaceType
  //      t)
  void *interface_cast(QAccessible::InterfaceType t) override {
    if (taken[11]) {
      int cuteHandled = 0;
      CuteQAccessibleComboBoxCall11 cuteCall = reinterpret_cast<CuteQAccessibleComboBoxCall11>(taken[11]);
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
    if (taken[12]) {
      int cuteHandled = 0;
      CuteQAccessibleComboBoxCall12 cuteCall = reinterpret_cast<CuteQAccessibleComboBoxCall12>(taken[12]);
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
    if (taken[13]) {
      int cuteHandled = 0;
      CuteQAccessibleComboBoxCall13 cuteCall = reinterpret_cast<CuteQAccessibleComboBoxCall13>(taken[13]);
      const QVariant * cuteGiven = cuteCall(this, static_cast<int>(key), &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QAccessibleWidgetV2::attributeValue(key);
  }
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
  //  bool QAccessibleWidget::isValid() const
  bool isValid() const override {
    if (taken[14]) {
      int cuteHandled = 0;
      CuteQAccessibleComboBoxCall14 cuteCall = reinterpret_cast<CuteQAccessibleComboBoxCall14>(taken[14]);
      bool cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QAccessibleWidget::isValid();
  }
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
  //  QWindow *QAccessibleWidget::window() const
  QWindow *window() const override {
    if (taken[15]) {
      int cuteHandled = 0;
      CuteQAccessibleComboBoxCall15 cuteCall = reinterpret_cast<CuteQAccessibleComboBoxCall15>(taken[15]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QWindow *>(cuteGiven);
    }
    return QAccessibleWidget::window();
  }
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
  //  QRect QAccessibleWidget::rect() const
  QRect rect() const override {
    if (taken[16]) {
      int cuteHandled = 0;
      CuteQAccessibleComboBoxCall16 cuteCall = reinterpret_cast<CuteQAccessibleComboBoxCall16>(taken[16]);
      const QRect * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QAccessibleWidget::rect();
  }
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
  //  QAccessibleInterface *QAccessibleWidget::parent() const
  QAccessibleInterface *parent() const override {
    if (taken[17]) {
      int cuteHandled = 0;
      CuteQAccessibleComboBoxCall17 cuteCall = reinterpret_cast<CuteQAccessibleComboBoxCall17>(taken[17]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QAccessibleInterface *>(cuteGiven);
    }
    return QAccessibleWidget::parent();
  }
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
  //  QAccessible::Role QAccessibleWidget::role() const
  QAccessible::Role role() const override {
    if (taken[18]) {
      int cuteHandled = 0;
      CuteQAccessibleComboBoxCall18 cuteCall = reinterpret_cast<CuteQAccessibleComboBoxCall18>(taken[18]);
      int cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QAccessible::Role>(cuteGiven);
    }
    return QAccessibleWidget::role();
  }
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
  //  QColor QAccessibleWidget::foregroundColor() const
  QColor foregroundColor() const override {
    if (taken[19]) {
      int cuteHandled = 0;
      CuteQAccessibleComboBoxCall19 cuteCall = reinterpret_cast<CuteQAccessibleComboBoxCall19>(taken[19]);
      const QColor * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QAccessibleWidget::foregroundColor();
  }
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
  //  QColor QAccessibleWidget::backgroundColor() const
  QColor backgroundColor() const override {
    if (taken[20]) {
      int cuteHandled = 0;
      CuteQAccessibleComboBoxCall20 cuteCall = reinterpret_cast<CuteQAccessibleComboBoxCall20>(taken[20]);
      const QColor * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QAccessibleWidget::backgroundColor();
  }
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
  //  QObject *QAccessibleObject::object() const
  QObject *object() const override {
    if (taken[21]) {
      int cuteHandled = 0;
      CuteQAccessibleComboBoxCall21 cuteCall = reinterpret_cast<CuteQAccessibleComboBoxCall21>(taken[21]);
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
    if (taken[22]) {
      int cuteHandled = 0;
      CuteQAccessibleComboBoxCall22 cuteCall = reinterpret_cast<CuteQAccessibleComboBoxCall22>(taken[22]);
      cuteCall(this, static_cast<int>(t), &text, &cuteHandled);
      if (cuteHandled) return;
    }
    QAccessibleObject::setText(t, text);
  }
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
  //  void QAccessibleInterface::virtual_hook(int id, void *data)
  void virtual_hook(int id, void *data) override {
    if (taken[23]) {
      int cuteHandled = 0;
      CuteQAccessibleComboBoxCall23 cuteCall = reinterpret_cast<CuteQAccessibleComboBoxCall23>(taken[23]);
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
    if (taken[24]) {
      int cuteHandled = 0;
      CuteQAccessibleComboBoxCall24 cuteCall = reinterpret_cast<CuteQAccessibleComboBoxCall24>(taken[24]);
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
};

#if QT_CONFIG(accessibility)
#if QT_CONFIG(combobox)
//  QAccessibleComboBox::QAccessibleComboBox(QWidget *w)
extern "C" Q_DECL_EXPORT
QAccessibleComboBox *ritual_ZN19QAccessibleComboBoxC1EP7QWidget(QWidget *w) {
  return new CuteQAccessibleComboBox(w);
}
#endif  // QT_CONFIG(combobox)
#endif  // QT_CONFIG(accessibility)

//  int QAccessibleComboBox::childCount() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK19QAccessibleComboBox10childCountEv(
    const QAccessibleComboBox *self) {
  return self->childCount();
}

//  QAccessibleInterface *QAccessibleComboBox::childAt(int x, int y) const
extern "C" Q_DECL_EXPORT
QAccessibleInterface *ritual_ZNK19QAccessibleComboBox7childAtEii(
    const QAccessibleComboBox *self,
    int x,
    int y) {
  return self->childAt(x, y);
}

//  int QAccessibleComboBox::indexOfChild(const QAccessibleInterface *child)
//      const
extern "C" Q_DECL_EXPORT
int ritual_ZNK19QAccessibleComboBox12indexOfChildEPK20QAccessibleInterface(
    const QAccessibleComboBox *self,
    const QAccessibleInterface *child) {
  return self->indexOfChild(child);
}

//  QAccessibleInterface *QAccessibleComboBox::child(int index) const
extern "C" Q_DECL_EXPORT
QAccessibleInterface *ritual_ZNK19QAccessibleComboBox5childEi(
    const QAccessibleComboBox *self,
    int index) {
  return self->child(index);
}

//  QAccessibleInterface *QAccessibleComboBox::focusChild() const
extern "C" Q_DECL_EXPORT
QAccessibleInterface *ritual_ZNK19QAccessibleComboBox10focusChildEv(
    const QAccessibleComboBox *self) {
  return self->focusChild();
}

//  QString QAccessibleComboBox::text(QAccessible::Text t) const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK19QAccessibleComboBox4textEN11QAccessible4TextE(
    const QAccessibleComboBox *self,
    QAccessible::Text t) {
  return new QString(self->text(t));
}

//  QAccessible::State QAccessibleComboBox::state() const
extern "C" Q_DECL_EXPORT
QAccessible::State *ritual_ZNK19QAccessibleComboBox5stateEv(
    const QAccessibleComboBox *self) {
  return new QAccessible::State(self->state());
}

//  QStringList QAccessibleComboBox::actionNames() const
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_ZNK19QAccessibleComboBox11actionNamesEv(
    const QAccessibleComboBox *self) {
  return new QList<QString>(self->actionNames());
}

//  QString QAccessibleComboBox::localizedActionDescription(const QString
//      &actionName) const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK19QAccessibleComboBox26localizedActionDescriptionERK7QString(
    const QAccessibleComboBox *self,
    const QString *actionName) {
  return new QString(self->localizedActionDescription(*actionName));
}

//  void QAccessibleComboBox::doAction(const QString &actionName)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QAccessibleComboBox8doActionERK7QString(
    QAccessibleComboBox *self,
    const QString *actionName) {
  self->doAction(*actionName);
}

//  QStringList QAccessibleComboBox::keyBindingsForAction(const QString
//      &actionName) const
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_ZNK19QAccessibleComboBox20keyBindingsForActionERK7QString(
    const QAccessibleComboBox *self,
    const QString *actionName) {
  return new QList<QString>(self->keyBindingsForAction(*actionName));
}

#if QT_CONFIG(accessibility)
#if QT_CONFIG(combobox)
//  QComboBox *QAccessibleComboBox::comboBox() const
extern "C" Q_DECL_EXPORT
QComboBox *ritual_ZNK19QAccessibleComboBox8comboBoxEv(
    const QAccessibleComboBox *self) {
  return self->comboBox();
}
#endif  // QT_CONFIG(combobox)
#endif  // QT_CONFIG(accessibility)

//  a Python function taken by a CuteQAccessibleComboBox, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QAccessibleComboBox(
    QAccessibleComboBox *self,
    const char *key,
    void *call) {
  return static_cast<CuteQAccessibleComboBox *>(self)->take(key, call);
}

#if QT_CONFIG(accessibility)
#if QT_CONFIG(combobox)
//  int QAccessibleComboBox::childCount() const
extern "C" Q_DECL_EXPORT
int ritual_own_ZNK19QAccessibleComboBox10childCountEv(
    const QAccessibleComboBox *self) {
  return self->QAccessibleComboBox::childCount();
}
#endif  // QT_CONFIG(combobox)
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
#if QT_CONFIG(combobox)
//  QAccessibleInterface *QAccessibleComboBox::childAt(int x, int y) const
extern "C" Q_DECL_EXPORT
QAccessibleInterface *ritual_own_ZNK19QAccessibleComboBox7childAtEii(
    const QAccessibleComboBox *self,
    int x,
    int y) {
  return self->QAccessibleComboBox::childAt(x, y);
}
#endif  // QT_CONFIG(combobox)
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
#if QT_CONFIG(combobox)
//  int QAccessibleComboBox::indexOfChild(const QAccessibleInterface *child)
//      const
extern "C" Q_DECL_EXPORT
int ritual_own_ZNK19QAccessibleComboBox12indexOfChildEPK20QAccessibleInterface(
    const QAccessibleComboBox *self,
    const QAccessibleInterface *child) {
  return self->QAccessibleComboBox::indexOfChild(child);
}
#endif  // QT_CONFIG(combobox)
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
#if QT_CONFIG(combobox)
//  QAccessibleInterface *QAccessibleComboBox::child(int index) const
extern "C" Q_DECL_EXPORT
QAccessibleInterface *ritual_own_ZNK19QAccessibleComboBox5childEi(
    const QAccessibleComboBox *self,
    int index) {
  return self->QAccessibleComboBox::child(index);
}
#endif  // QT_CONFIG(combobox)
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
#if QT_CONFIG(combobox)
//  QAccessibleInterface *QAccessibleComboBox::focusChild() const
extern "C" Q_DECL_EXPORT
QAccessibleInterface *ritual_own_ZNK19QAccessibleComboBox10focusChildEv(
    const QAccessibleComboBox *self) {
  return self->QAccessibleComboBox::focusChild();
}
#endif  // QT_CONFIG(combobox)
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
#if QT_CONFIG(combobox)
//  QString QAccessibleComboBox::text(QAccessible::Text t) const
extern "C" Q_DECL_EXPORT
QString *ritual_own_ZNK19QAccessibleComboBox4textEN11QAccessible4TextE(
    const QAccessibleComboBox *self,
    QAccessible::Text t) {
  return new QString(self->QAccessibleComboBox::text(t));
}
#endif  // QT_CONFIG(combobox)
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
#if QT_CONFIG(combobox)
//  QAccessible::State QAccessibleComboBox::state() const
extern "C" Q_DECL_EXPORT
QAccessible::State *ritual_own_ZNK19QAccessibleComboBox5stateEv(
    const QAccessibleComboBox *self) {
  return new QAccessible::State(self->QAccessibleComboBox::state());
}
#endif  // QT_CONFIG(combobox)
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
#if QT_CONFIG(combobox)
//  QString QAccessibleComboBox::localizedActionDescription(const QString
//      &actionName) const
extern "C" Q_DECL_EXPORT
QString *ritual_own_ZNK19QAccessibleComboBox26localizedActionDescriptionERK7QString(
    const QAccessibleComboBox *self,
    const QString *actionName) {
  return new QString(
      self->QAccessibleComboBox::localizedActionDescription(
          *actionName));
}
#endif  // QT_CONFIG(combobox)
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
#if QT_CONFIG(combobox)
//  void QAccessibleComboBox::doAction(const QString &actionName)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN19QAccessibleComboBox8doActionERK7QString(
    QAccessibleComboBox *self,
    const QString *actionName) {
  self->QAccessibleComboBox::doAction(*actionName);
}
#endif  // QT_CONFIG(combobox)
#endif  // QT_CONFIG(accessibility)

#endif  // QT_CONFIG(combobox)
#endif  // QT_CONFIG(accessibility)
#endif  // QT_CONFIG(accessibility)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
#if QT_CONFIG(combobox)

#if QT_CONFIG(accessibility)
#if QT_CONFIG(combobox)
//  QStringList QAccessibleComboBox::actionNames() const
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_own_ZNK19QAccessibleComboBox11actionNamesEv(
    const QAccessibleComboBox *self) {
  return new QList<QString>(self->QAccessibleComboBox::actionNames());
}
#endif  // QT_CONFIG(combobox)
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
#if QT_CONFIG(combobox)
//  QStringList QAccessibleComboBox::keyBindingsForAction(const QString
//      &actionName) const
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_own_ZNK19QAccessibleComboBox20keyBindingsForActionERK7QString(
    const QAccessibleComboBox *self,
    const QString *actionName) {
  return new QList<QString>(
      self->QAccessibleComboBox::keyBindingsForAction(
          *actionName));
}
#endif  // QT_CONFIG(combobox)
#endif  // QT_CONFIG(accessibility)

#endif  // QT_CONFIG(combobox)
#endif  // QT_CONFIG(accessibility)
#endif  // QT_CONFIG(accessibility)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
#if QT_CONFIG(combobox)

//  the QMetaType of QAccessibleComboBox, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QAccessibleComboBox() {
  return new QMetaType(QMetaType::fromType<QAccessibleComboBox>());
}

#endif  // QT_CONFIG(combobox)
#endif  // QT_CONFIG(accessibility)
#endif  // QT_CONFIG(accessibility)
