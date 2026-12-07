//  Written by dev_tooling.RitualGenerator from the records of
//  QtWidgets/6.12.0/QtWidgets/private/qaccessiblewidgets_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtGui/qtguiglobal.h>
#include <QtWidgets/qtwidgetsglobal.h>
#include <QtWidgets/private/qtwidgetsglobal_p.h>
#if QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
#if QT_CONFIG(mdiarea)
#include <QtWidgets/private/qtwidgetsglobal_p.h>
#include <QtWidgets/QtWidgets>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtWidgets/private/qaccessiblewidgets_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtGui/qaccessible.h>
#include <QtCore/qrect.h>
#include <QtCore/qvariant.h>
#include <QtGui/qcolor.h>
#include <cstring>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtWidgets/private/qaccessiblewidgets_p.h>
#include <QtGui/qabstracttextdocumentlayout.h>
#include <QtWidgets/qapplication.h>
#include <QtGui/qclipboard.h>
#include <QtGui/qtextdocument.h>
#include <QtGui/qtextobject.h>
#if QT_CONFIG(textedit)
#include <QtWidgets/qplaintextedit.h>
#include <QtWidgets/qtextedit.h>
#include <QtWidgets/private/qtextedit_p.h>
#endif
#include <QtCore/qtextboundaryfinder.h>
#if QT_CONFIG(scrollbar)
#include <QtWidgets/qscrollbar.h>
#endif
#include <QtCore/qdebug.h>
#include <QtWidgets/QApplication>
#if QT_CONFIG(stackedwidget)
#include <QtWidgets/QStackedWidget>
#endif
#if QT_CONFIG(toolbox)
#include <QtWidgets/QToolBox>
#endif
#if QT_CONFIG(mdiarea)
#include <QtWidgets/QMdiArea>
#include <QtWidgets/QMdiSubWindow>
#endif
#if QT_CONFIG(dialogbuttonbox)
#include <QtWidgets/QDialogButtonBox>
#endif
#include <limits.h>
#if QT_CONFIG(rubberband)
#include <QtWidgets/QRubberBand>
#endif
#if QT_CONFIG(textbrowser)
#include <QtWidgets/QTextBrowser>
#endif
#if QT_CONFIG(calendarwidget)
#include <QtWidgets/QCalendarWidget>
#endif
#if QT_CONFIG(itemviews)
#include <QtWidgets/QAbstractItemView>
#endif
#if QT_CONFIG(dockwidget)
#include <QtWidgets/QDockWidget>
#include <QtWidgets/private/qdockwidget_p.h>
#endif
#if QT_CONFIG(mainwindow)
#include <QtWidgets/QMainWindow>
#endif
#include <QtWidgets/QFocusFrame>
#if QT_CONFIG(menu)
#include <QtWidgets/QMenu>
#endif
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

//  from src/widgets/accessible/qaccessiblewidgets.cpp, line 411, as _ZN23QAccessibleMdiSubWindow7setTextEN11QAccessible4TextERK7QString
#if QT_CONFIG(accessibility)
#if QT_CONFIG(mdiarea)
inline void QAccessibleMdiSubWindow::setText(QAccessible::Text textType, const QString &text)
{
    if (textType == QAccessible::Name)
        mdiSubWindow()->setWindowTitle(text);
    else
        QAccessibleWidgetV2::setText(textType, text);
}
#endif  // QT_CONFIG(mdiarea)
#endif  // QT_CONFIG(accessibility)

//  from src/widgets/accessible/qaccessiblewidgets.cpp, line 440, as _ZNK23QAccessibleMdiSubWindow10childCountEv
#if QT_CONFIG(accessibility)
#if QT_CONFIG(mdiarea)
inline int QAccessibleMdiSubWindow::childCount() const
{
    if (mdiSubWindow()->widget())
        return 1;
    return 0;
}
#endif  // QT_CONFIG(mdiarea)
#endif  // QT_CONFIG(accessibility)

//  from src/widgets/accessible/qaccessiblewidgets.cpp, line 456, as _ZNK23QAccessibleMdiSubWindow12indexOfChildEPK20QAccessibleInterface
#if QT_CONFIG(accessibility)
#if QT_CONFIG(mdiarea)
inline int QAccessibleMdiSubWindow::indexOfChild(const QAccessibleInterface *child) const
{
    if (child && child->object() && child->object() == mdiSubWindow()->widget())
        return 0;
    return -1;
}
#endif  // QT_CONFIG(mdiarea)
#endif  // QT_CONFIG(accessibility)

//  from src/widgets/accessible/qaccessiblewidgets.cpp, line 463, as _ZNK23QAccessibleMdiSubWindow4rectEv
#if QT_CONFIG(accessibility)
#if QT_CONFIG(mdiarea)
inline QRect QAccessibleMdiSubWindow::rect() const
{
    if (mdiSubWindow()->isHidden())
        return QRect();
    if (!mdiSubWindow()->parent())
        return QAccessibleWidgetV2::rect();
    const QPoint pos = mdiSubWindow()->mapToGlobal(QPoint(0, 0));
    return QRect(pos, mdiSubWindow()->size());
}
#endif  // QT_CONFIG(mdiarea)
#endif  // QT_CONFIG(accessibility)

//  from src/widgets/accessible/qaccessiblewidgets.cpp, line 401, as _ZNK23QAccessibleMdiSubWindow4textEN11QAccessible4TextE
#if QT_CONFIG(accessibility)
#if QT_CONFIG(mdiarea)
inline QString QAccessibleMdiSubWindow::text(QAccessible::Text textType) const
{
    if (textType == QAccessible::Name) {
        QString title = mdiSubWindow()->windowTitle();
        title.remove("[*]"_L1);
        return title;
    }
    return QAccessibleWidgetV2::text(textType);
}
#endif  // QT_CONFIG(mdiarea)
#endif  // QT_CONFIG(accessibility)

//  from src/widgets/accessible/qaccessiblewidgets.cpp, line 447, as _ZNK23QAccessibleMdiSubWindow5childEi
#if QT_CONFIG(accessibility)
#if QT_CONFIG(mdiarea)
inline QAccessibleInterface *QAccessibleMdiSubWindow::child(int index) const
{
    QMdiSubWindow *source = mdiSubWindow();
    if (index != 0 || !source->widget())
        return nullptr;

    return QAccessible::queryAccessibleInterface(source->widget());
}
#endif  // QT_CONFIG(mdiarea)
#endif  // QT_CONFIG(accessibility)

//  from src/widgets/accessible/qaccessiblewidgets.cpp, line 419, as _ZNK23QAccessibleMdiSubWindow5stateEv
#if QT_CONFIG(accessibility)
#if QT_CONFIG(mdiarea)
inline QAccessible::State QAccessibleMdiSubWindow::state() const
{
    QAccessible::State state;
    state.focusable = true;
    if (!mdiSubWindow()->isMaximized()) {
        state.movable = true;
        state.sizeable = true;
    }
    if (mdiSubWindow()->isAncestorOf(QApplication::focusWidget())
            || QApplication::focusWidget() == mdiSubWindow())
        state.focused = true;
    if (!mdiSubWindow()->isVisible())
        state.invisible = true;
    if (const QWidget *parent = mdiSubWindow()->parentWidget())
        if (!parent->contentsRect().contains(mdiSubWindow()->geometry()))
            state.offscreen = true;
    if (!mdiSubWindow()->isEnabled())
        state.disabled = true;
    return state;
}
#endif  // QT_CONFIG(mdiarea)
#endif  // QT_CONFIG(accessibility)

//  from src/widgets/accessible/qaccessiblewidgets.cpp, line 395, as _ZN23QAccessibleMdiSubWindowC1EP7QWidget
#if QT_CONFIG(accessibility)
#if QT_CONFIG(mdiarea)
inline QAccessibleMdiSubWindow::QAccessibleMdiSubWindow(QWidget *widget)
    : QAccessibleWidgetV2(widget, QAccessible::Window)
{
    Q_ASSERT(qobject_cast<QMdiSubWindow *>(widget));
}
#endif  // QT_CONFIG(mdiarea)
#endif  // QT_CONFIG(accessibility)

//  from src/widgets/accessible/qaccessiblewidgets.cpp, line 473, as _ZNK23QAccessibleMdiSubWindow12mdiSubWindowEv
#if QT_CONFIG(accessibility)
#if QT_CONFIG(mdiarea)
inline QMdiSubWindow *QAccessibleMdiSubWindow::mdiSubWindow() const
{
    return static_cast<QMdiSubWindow *>(object());
}
#endif  // QT_CONFIG(mdiarea)
#endif  // QT_CONFIG(accessibility)
//  -----------------------------------------------------------------------

//  A QAccessibleMdiSubWindow that Python can take functions over in. Every QAccessibleMdiSubWindow
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if QT_CONFIG(accessibility)
#if QT_CONFIG(mdiarea)
typedef QString * (*CuteQAccessibleMdiSubWindowCall0)(const void *, int, int *);
#endif  // QT_CONFIG(mdiarea)
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
#if QT_CONFIG(mdiarea)
typedef void (*CuteQAccessibleMdiSubWindowCall1)(const void *, int, const QString *, int *);
#endif  // QT_CONFIG(mdiarea)
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
#if QT_CONFIG(mdiarea)
typedef const QAccessible::State * (*CuteQAccessibleMdiSubWindowCall2)(const void *, int *);
#endif  // QT_CONFIG(mdiarea)
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
#if QT_CONFIG(mdiarea)
typedef int (*CuteQAccessibleMdiSubWindowCall3)(const void *, int *);
#endif  // QT_CONFIG(mdiarea)
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
#if QT_CONFIG(mdiarea)
typedef void * (*CuteQAccessibleMdiSubWindowCall4)(const void *, int, int *);
#endif  // QT_CONFIG(mdiarea)
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
#if QT_CONFIG(mdiarea)
typedef int (*CuteQAccessibleMdiSubWindowCall5)(const void *, const QAccessibleInterface *, int *);
#endif  // QT_CONFIG(mdiarea)
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
#if QT_CONFIG(mdiarea)
typedef const QRect * (*CuteQAccessibleMdiSubWindowCall6)(const void *, int *);
#endif  // QT_CONFIG(mdiarea)
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef void * (*CuteQAccessibleMdiSubWindowCall7)(const void *, int, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef const QList<QAccessible::Attribute> * (*CuteQAccessibleMdiSubWindowCall8)(const void *, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef const QVariant * (*CuteQAccessibleMdiSubWindowCall9)(const void *, int, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef bool (*CuteQAccessibleMdiSubWindowCall10)(const void *, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef void * (*CuteQAccessibleMdiSubWindowCall11)(const void *, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef void * (*CuteQAccessibleMdiSubWindowCall12)(const void *, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef void * (*CuteQAccessibleMdiSubWindowCall13)(const void *, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef int (*CuteQAccessibleMdiSubWindowCall14)(const void *, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef const QColor * (*CuteQAccessibleMdiSubWindowCall15)(const void *, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef const QColor * (*CuteQAccessibleMdiSubWindowCall16)(const void *, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef const QList<QString> * (*CuteQAccessibleMdiSubWindowCall17)(const void *, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef void (*CuteQAccessibleMdiSubWindowCall18)(const void *, const QString *, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef const QList<QString> * (*CuteQAccessibleMdiSubWindowCall19)(const void *, const QString *, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef void * (*CuteQAccessibleMdiSubWindowCall20)(const void *, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef void * (*CuteQAccessibleMdiSubWindowCall21)(const void *, int, int, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef void (*CuteQAccessibleMdiSubWindowCall22)(const void *, int, void *, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef QString * (*CuteQAccessibleMdiSubWindowCall23)(const void *, const QString *, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef QString * (*CuteQAccessibleMdiSubWindowCall24)(const void *, const QString *, int *);
#endif  // QT_CONFIG(accessibility)
class CuteQAccessibleMdiSubWindow : public QAccessibleMdiSubWindow {
public:
  using QAccessibleMdiSubWindow::QAccessibleMdiSubWindow;
  void *taken[25] = {};

  bool take(const char *key, void *call) {
#if QT_CONFIG(accessibility)
#if QT_CONFIG(mdiarea)
    if (!std::strcmp(key, "_ZNK20QAccessibleInterface4textEN11QAccessible4TextE")) {
      taken[0] = call;
      return true;
    }
#endif  // QT_CONFIG(mdiarea)
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
#if QT_CONFIG(mdiarea)
    if (!std::strcmp(key, "_ZN20QAccessibleInterface7setTextEN11QAccessible4TextERK7QString")) {
      taken[1] = call;
      return true;
    }
#endif  // QT_CONFIG(mdiarea)
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
#if QT_CONFIG(mdiarea)
    if (!std::strcmp(key, "_ZNK20QAccessibleInterface5stateEv")) {
      taken[2] = call;
      return true;
    }
#endif  // QT_CONFIG(mdiarea)
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
#if QT_CONFIG(mdiarea)
    if (!std::strcmp(key, "_ZNK20QAccessibleInterface10childCountEv")) {
      taken[3] = call;
      return true;
    }
#endif  // QT_CONFIG(mdiarea)
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
#if QT_CONFIG(mdiarea)
    if (!std::strcmp(key, "_ZNK20QAccessibleInterface5childEi")) {
      taken[4] = call;
      return true;
    }
#endif  // QT_CONFIG(mdiarea)
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
#if QT_CONFIG(mdiarea)
    if (!std::strcmp(key, "_ZNK20QAccessibleInterface12indexOfChildEPKS_")) {
      taken[5] = call;
      return true;
    }
#endif  // QT_CONFIG(mdiarea)
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
#if QT_CONFIG(mdiarea)
    if (!std::strcmp(key, "_ZNK20QAccessibleInterface4rectEv")) {
      taken[6] = call;
      return true;
    }
#endif  // QT_CONFIG(mdiarea)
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
    if (!std::strcmp(key, "_ZNK20QAccessibleInterface10focusChildEv")) {
      taken[12] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZNK20QAccessibleInterface6parentEv")) {
      taken[13] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZNK20QAccessibleInterface4roleEv")) {
      taken[14] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZNK20QAccessibleInterface15foregroundColorEv")) {
      taken[15] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZNK20QAccessibleInterface15backgroundColorEv")) {
      taken[16] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZNK26QAccessibleActionInterface11actionNamesEv")) {
      taken[17] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZN26QAccessibleActionInterface8doActionERK7QString")) {
      taken[18] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZNK26QAccessibleActionInterface20keyBindingsForActionERK7QString")) {
      taken[19] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZNK20QAccessibleInterface6objectEv")) {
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
#if QT_CONFIG(mdiarea)
  //  QString QAccessibleMdiSubWindow::text(QAccessible::Text textType)
  //      const
  QString text(QAccessible::Text textType) const override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQAccessibleMdiSubWindowCall0 cuteCall = reinterpret_cast<CuteQAccessibleMdiSubWindowCall0>(taken[0]);
      QString * cuteGiven = cuteCall(this, static_cast<int>(textType), &cuteHandled);
      if (cuteHandled && cuteGiven) {
        QString cuteBack(*cuteGiven);
        delete cuteGiven;
        return cuteBack;
      }
    }
    return QAccessibleMdiSubWindow::text(textType);
  }
#endif  // QT_CONFIG(mdiarea)
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
#if QT_CONFIG(mdiarea)
  //  void QAccessibleMdiSubWindow::setText(QAccessible::Text textType,
  //      const QString &text)
  void setText(QAccessible::Text textType, const QString &text) override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQAccessibleMdiSubWindowCall1 cuteCall = reinterpret_cast<CuteQAccessibleMdiSubWindowCall1>(taken[1]);
      cuteCall(this, static_cast<int>(textType), &text, &cuteHandled);
      if (cuteHandled) return;
    }
    QAccessibleMdiSubWindow::setText(textType, text);
  }
#endif  // QT_CONFIG(mdiarea)
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
#if QT_CONFIG(mdiarea)
  //  QAccessible::State QAccessibleMdiSubWindow::state() const
  QAccessible::State state() const override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQAccessibleMdiSubWindowCall2 cuteCall = reinterpret_cast<CuteQAccessibleMdiSubWindowCall2>(taken[2]);
      const QAccessible::State * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QAccessibleMdiSubWindow::state();
  }
#endif  // QT_CONFIG(mdiarea)
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
#if QT_CONFIG(mdiarea)
  //  int QAccessibleMdiSubWindow::childCount() const
  int childCount() const override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQAccessibleMdiSubWindowCall3 cuteCall = reinterpret_cast<CuteQAccessibleMdiSubWindowCall3>(taken[3]);
      int cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QAccessibleMdiSubWindow::childCount();
  }
#endif  // QT_CONFIG(mdiarea)
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
#if QT_CONFIG(mdiarea)
  //  QAccessibleInterface *QAccessibleMdiSubWindow::child(int index) const
  QAccessibleInterface *child(int index) const override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteQAccessibleMdiSubWindowCall4 cuteCall = reinterpret_cast<CuteQAccessibleMdiSubWindowCall4>(taken[4]);
      void * cuteGiven = cuteCall(this, index, &cuteHandled);
      if (cuteHandled) return static_cast<QAccessibleInterface *>(cuteGiven);
    }
    return QAccessibleMdiSubWindow::child(index);
  }
#endif  // QT_CONFIG(mdiarea)
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
#if QT_CONFIG(mdiarea)
  //  int QAccessibleMdiSubWindow::indexOfChild(const QAccessibleInterface
  //      *child) const
  int indexOfChild(const QAccessibleInterface *child) const override {
    if (taken[5]) {
      int cuteHandled = 0;
      CuteQAccessibleMdiSubWindowCall5 cuteCall = reinterpret_cast<CuteQAccessibleMdiSubWindowCall5>(taken[5]);
      int cuteGiven = cuteCall(this, child, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QAccessibleMdiSubWindow::indexOfChild(child);
  }
#endif  // QT_CONFIG(mdiarea)
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
#if QT_CONFIG(mdiarea)
  //  QRect QAccessibleMdiSubWindow::rect() const
  QRect rect() const override {
    if (taken[6]) {
      int cuteHandled = 0;
      CuteQAccessibleMdiSubWindowCall6 cuteCall = reinterpret_cast<CuteQAccessibleMdiSubWindowCall6>(taken[6]);
      const QRect * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QAccessibleMdiSubWindow::rect();
  }
#endif  // QT_CONFIG(mdiarea)
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
  //  void *QAccessibleWidgetV2::interface_cast(QAccessible::InterfaceType
  //      t)
  void *interface_cast(QAccessible::InterfaceType t) override {
    if (taken[7]) {
      int cuteHandled = 0;
      CuteQAccessibleMdiSubWindowCall7 cuteCall = reinterpret_cast<CuteQAccessibleMdiSubWindowCall7>(taken[7]);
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
      CuteQAccessibleMdiSubWindowCall8 cuteCall = reinterpret_cast<CuteQAccessibleMdiSubWindowCall8>(taken[8]);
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
      CuteQAccessibleMdiSubWindowCall9 cuteCall = reinterpret_cast<CuteQAccessibleMdiSubWindowCall9>(taken[9]);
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
      CuteQAccessibleMdiSubWindowCall10 cuteCall = reinterpret_cast<CuteQAccessibleMdiSubWindowCall10>(taken[10]);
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
      CuteQAccessibleMdiSubWindowCall11 cuteCall = reinterpret_cast<CuteQAccessibleMdiSubWindowCall11>(taken[11]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QWindow *>(cuteGiven);
    }
    return QAccessibleWidget::window();
  }
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
  //  QAccessibleInterface *QAccessibleWidget::focusChild() const
  QAccessibleInterface *focusChild() const override {
    if (taken[12]) {
      int cuteHandled = 0;
      CuteQAccessibleMdiSubWindowCall12 cuteCall = reinterpret_cast<CuteQAccessibleMdiSubWindowCall12>(taken[12]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QAccessibleInterface *>(cuteGiven);
    }
    return QAccessibleWidget::focusChild();
  }
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
  //  QAccessibleInterface *QAccessibleWidget::parent() const
  QAccessibleInterface *parent() const override {
    if (taken[13]) {
      int cuteHandled = 0;
      CuteQAccessibleMdiSubWindowCall13 cuteCall = reinterpret_cast<CuteQAccessibleMdiSubWindowCall13>(taken[13]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QAccessibleInterface *>(cuteGiven);
    }
    return QAccessibleWidget::parent();
  }
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
  //  QAccessible::Role QAccessibleWidget::role() const
  QAccessible::Role role() const override {
    if (taken[14]) {
      int cuteHandled = 0;
      CuteQAccessibleMdiSubWindowCall14 cuteCall = reinterpret_cast<CuteQAccessibleMdiSubWindowCall14>(taken[14]);
      int cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QAccessible::Role>(cuteGiven);
    }
    return QAccessibleWidget::role();
  }
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
  //  QColor QAccessibleWidget::foregroundColor() const
  QColor foregroundColor() const override {
    if (taken[15]) {
      int cuteHandled = 0;
      CuteQAccessibleMdiSubWindowCall15 cuteCall = reinterpret_cast<CuteQAccessibleMdiSubWindowCall15>(taken[15]);
      const QColor * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QAccessibleWidget::foregroundColor();
  }
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
  //  QColor QAccessibleWidget::backgroundColor() const
  QColor backgroundColor() const override {
    if (taken[16]) {
      int cuteHandled = 0;
      CuteQAccessibleMdiSubWindowCall16 cuteCall = reinterpret_cast<CuteQAccessibleMdiSubWindowCall16>(taken[16]);
      const QColor * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QAccessibleWidget::backgroundColor();
  }
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
  //  QStringList QAccessibleWidget::actionNames() const
  QStringList actionNames() const override {
    if (taken[17]) {
      int cuteHandled = 0;
      CuteQAccessibleMdiSubWindowCall17 cuteCall = reinterpret_cast<CuteQAccessibleMdiSubWindowCall17>(taken[17]);
      const QList<QString> * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QAccessibleWidget::actionNames();
  }
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
  //  void QAccessibleWidget::doAction(const QString &actionName)
  void doAction(const QString &actionName) override {
    if (taken[18]) {
      int cuteHandled = 0;
      CuteQAccessibleMdiSubWindowCall18 cuteCall = reinterpret_cast<CuteQAccessibleMdiSubWindowCall18>(taken[18]);
      cuteCall(this, &actionName, &cuteHandled);
      if (cuteHandled) return;
    }
    QAccessibleWidget::doAction(actionName);
  }
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
  //  QStringList QAccessibleWidget::keyBindingsForAction(const QString
  //      &actionName) const
  QStringList keyBindingsForAction(
      const QString &actionName) const override {
    if (taken[19]) {
      int cuteHandled = 0;
      CuteQAccessibleMdiSubWindowCall19 cuteCall = reinterpret_cast<CuteQAccessibleMdiSubWindowCall19>(taken[19]);
      const QList<QString> * cuteGiven = cuteCall(this, &actionName, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QAccessibleWidget::keyBindingsForAction(actionName);
  }
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
  //  QObject *QAccessibleObject::object() const
  QObject *object() const override {
    if (taken[20]) {
      int cuteHandled = 0;
      CuteQAccessibleMdiSubWindowCall20 cuteCall = reinterpret_cast<CuteQAccessibleMdiSubWindowCall20>(taken[20]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QObject *>(cuteGiven);
    }
    return QAccessibleObject::object();
  }
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
  //  QAccessibleInterface *QAccessibleObject::childAt(int x, int y) const
  QAccessibleInterface *childAt(int x, int y) const override {
    if (taken[21]) {
      int cuteHandled = 0;
      CuteQAccessibleMdiSubWindowCall21 cuteCall = reinterpret_cast<CuteQAccessibleMdiSubWindowCall21>(taken[21]);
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
      CuteQAccessibleMdiSubWindowCall22 cuteCall = reinterpret_cast<CuteQAccessibleMdiSubWindowCall22>(taken[22]);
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
      CuteQAccessibleMdiSubWindowCall23 cuteCall = reinterpret_cast<CuteQAccessibleMdiSubWindowCall23>(taken[23]);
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
      CuteQAccessibleMdiSubWindowCall24 cuteCall = reinterpret_cast<CuteQAccessibleMdiSubWindowCall24>(taken[24]);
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

#if QT_CONFIG(accessibility)
#if QT_CONFIG(mdiarea)
//  QAccessibleMdiSubWindow::QAccessibleMdiSubWindow(QWidget *widget)
extern "C" Q_DECL_EXPORT
QAccessibleMdiSubWindow *ritual_ZN23QAccessibleMdiSubWindowC1EP7QWidget(
    QWidget *widget) {
  return new CuteQAccessibleMdiSubWindow(widget);
}
#endif  // QT_CONFIG(mdiarea)
#endif  // QT_CONFIG(accessibility)

//  QString QAccessibleMdiSubWindow::text(QAccessible::Text textType) const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK23QAccessibleMdiSubWindow4textEN11QAccessible4TextE(
    const QAccessibleMdiSubWindow *self,
    QAccessible::Text textType) {
  return new QString(self->text(textType));
}

//  void QAccessibleMdiSubWindow::setText(QAccessible::Text textType, const
//      QString &text)
extern "C" Q_DECL_EXPORT
void ritual_ZN23QAccessibleMdiSubWindow7setTextEN11QAccessible4TextERK7QString(
    QAccessibleMdiSubWindow *self,
    QAccessible::Text textType,
    const QString *text) {
  self->setText(textType, *text);
}

//  QAccessible::State QAccessibleMdiSubWindow::state() const
extern "C" Q_DECL_EXPORT
QAccessible::State *ritual_ZNK23QAccessibleMdiSubWindow5stateEv(
    const QAccessibleMdiSubWindow *self) {
  return new QAccessible::State(self->state());
}

//  int QAccessibleMdiSubWindow::childCount() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK23QAccessibleMdiSubWindow10childCountEv(
    const QAccessibleMdiSubWindow *self) {
  return self->childCount();
}

//  QAccessibleInterface *QAccessibleMdiSubWindow::child(int index) const
extern "C" Q_DECL_EXPORT
QAccessibleInterface *ritual_ZNK23QAccessibleMdiSubWindow5childEi(
    const QAccessibleMdiSubWindow *self,
    int index) {
  return self->child(index);
}

//  int QAccessibleMdiSubWindow::indexOfChild(const QAccessibleInterface
//      *child) const
extern "C" Q_DECL_EXPORT
int ritual_ZNK23QAccessibleMdiSubWindow12indexOfChildEPK20QAccessibleInterface(
    const QAccessibleMdiSubWindow *self,
    const QAccessibleInterface *child) {
  return self->indexOfChild(child);
}

//  QRect QAccessibleMdiSubWindow::rect() const
extern "C" Q_DECL_EXPORT
QRect *ritual_ZNK23QAccessibleMdiSubWindow4rectEv(
    const QAccessibleMdiSubWindow *self) {
  return new QRect(self->rect());
}

#if QT_CONFIG(accessibility)
#if QT_CONFIG(mdiarea)
//  QMdiSubWindow *QAccessibleMdiSubWindow::mdiSubWindow() const
extern "C" Q_DECL_EXPORT
QMdiSubWindow *ritual_ZNK23QAccessibleMdiSubWindow12mdiSubWindowEv(
    const QAccessibleMdiSubWindow *self) {
  return self->mdiSubWindow();
}
#endif  // QT_CONFIG(mdiarea)
#endif  // QT_CONFIG(accessibility)

//  a Python function taken by a CuteQAccessibleMdiSubWindow, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QAccessibleMdiSubWindow(
    QAccessibleMdiSubWindow *self,
    const char *key,
    void *call) {
  return static_cast<CuteQAccessibleMdiSubWindow *>(self)->take(key, call);
}

#if QT_CONFIG(accessibility)
#if QT_CONFIG(mdiarea)
//  QString QAccessibleMdiSubWindow::text(QAccessible::Text textType) const
extern "C" Q_DECL_EXPORT
QString *ritual_own_ZNK23QAccessibleMdiSubWindow4textEN11QAccessible4TextE(
    const QAccessibleMdiSubWindow *self,
    QAccessible::Text textType) {
  return new QString(self->QAccessibleMdiSubWindow::text(textType));
}
#endif  // QT_CONFIG(mdiarea)
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
#if QT_CONFIG(mdiarea)
//  void QAccessibleMdiSubWindow::setText(QAccessible::Text textType, const
//      QString &text)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN23QAccessibleMdiSubWindow7setTextEN11QAccessible4TextERK7QString(
    QAccessibleMdiSubWindow *self,
    QAccessible::Text textType,
    const QString *text) {
  self->QAccessibleMdiSubWindow::setText(textType, *text);
}
#endif  // QT_CONFIG(mdiarea)
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
#if QT_CONFIG(mdiarea)
//  QAccessible::State QAccessibleMdiSubWindow::state() const
extern "C" Q_DECL_EXPORT
QAccessible::State *ritual_own_ZNK23QAccessibleMdiSubWindow5stateEv(
    const QAccessibleMdiSubWindow *self) {
  return new QAccessible::State(self->QAccessibleMdiSubWindow::state());
}
#endif  // QT_CONFIG(mdiarea)
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
#if QT_CONFIG(mdiarea)
//  int QAccessibleMdiSubWindow::childCount() const
extern "C" Q_DECL_EXPORT
int ritual_own_ZNK23QAccessibleMdiSubWindow10childCountEv(
    const QAccessibleMdiSubWindow *self) {
  return self->QAccessibleMdiSubWindow::childCount();
}
#endif  // QT_CONFIG(mdiarea)
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
#if QT_CONFIG(mdiarea)
//  QAccessibleInterface *QAccessibleMdiSubWindow::child(int index) const
extern "C" Q_DECL_EXPORT
QAccessibleInterface *ritual_own_ZNK23QAccessibleMdiSubWindow5childEi(
    const QAccessibleMdiSubWindow *self,
    int index) {
  return self->QAccessibleMdiSubWindow::child(index);
}
#endif  // QT_CONFIG(mdiarea)
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
#if QT_CONFIG(mdiarea)
//  int QAccessibleMdiSubWindow::indexOfChild(const QAccessibleInterface
//      *child) const
extern "C" Q_DECL_EXPORT
int ritual_own_ZNK23QAccessibleMdiSubWindow12indexOfChildEPK20QAccessibleInterface(
    const QAccessibleMdiSubWindow *self,
    const QAccessibleInterface *child) {
  return self->QAccessibleMdiSubWindow::indexOfChild(child);
}
#endif  // QT_CONFIG(mdiarea)
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
#if QT_CONFIG(mdiarea)
//  QRect QAccessibleMdiSubWindow::rect() const
extern "C" Q_DECL_EXPORT
QRect *ritual_own_ZNK23QAccessibleMdiSubWindow4rectEv(
    const QAccessibleMdiSubWindow *self) {
  return new QRect(self->QAccessibleMdiSubWindow::rect());
}
#endif  // QT_CONFIG(mdiarea)
#endif  // QT_CONFIG(accessibility)

#endif  // QT_CONFIG(mdiarea)
#endif  // QT_CONFIG(accessibility)
#endif  // QT_CONFIG(accessibility)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
#if QT_CONFIG(mdiarea)

//  the QMetaType of QAccessibleMdiSubWindow, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QAccessibleMdiSubWindow() {
  return new QMetaType(QMetaType::fromType<QAccessibleMdiSubWindow>());
}

#endif  // QT_CONFIG(mdiarea)
#endif  // QT_CONFIG(accessibility)
#endif  // QT_CONFIG(accessibility)
