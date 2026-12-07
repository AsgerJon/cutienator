//  Written by dev_tooling.RitualGenerator from the records of QtWebEngineWid
//  gets/6.12.0/QtWebEngineWidgets/private/qwebengine_accessible_p.h, Qt
//  6.12.0. Edited by hand on 2026-11-27, and on 2026-11-30: the table of
//  virtual functions of QWebEngineViewAccessible, which Qt's library does
//  not offer, is written here from copies, and the constructor's ritual
//  is back. Two of those functions, isValid and child, call WebEngine's
//  Chromium side (QWebEnginePagePrivate, WebContentsAdapter), whose
//  headers Qt does not install; their copies ask Qt's own interface of
//  the same view instead, which runs Qt's code for them. Kept as it is
//  when the generator runs again.
#include <QtGui/qtguiglobal.h>
#include <QtWebEngineWidgets/qtwebenginewidgetsglobal.h>
#include <QtCore/private/qglobal_p.h>
#if QT_CONFIG(accessibility)
#include <QtCore/private/qglobal_p.h>
#include <QtWebEngineWidgets/QtWebEngineWidgets>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtWebEngineWidgets/private/qwebengine_accessible_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtWebEngineWidgets/private/qwebengine_accessible_p.h>
#include <QtWebEngineWidgets/qwebengineview.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qtwebengine/src/webenginewidgets/qwebengine_accessible.cpp, line 29, as _ZNK24QWebEngineViewAccessible10focusChildEv
inline QAccessibleInterface *QWebEngineViewAccessible::focusChild() const
{
    if (child(0) && child(0)->focusChild())
        return child(0)->focusChild();
    return const_cast<QWebEngineViewAccessible *>(this);
}

//  from ../qtwebengine/src/webenginewidgets/qwebengine_accessible.cpp, line 36, as _ZNK24QWebEngineViewAccessible10childCountEv
inline int QWebEngineViewAccessible::childCount() const
{
    return child(0) ? 1 : 0;
}

//  from ../qtwebengine/src/webenginewidgets/qwebengine_accessible.cpp, line 48, as _ZNK24QWebEngineViewAccessible12indexOfChildEPK20QAccessibleInterface
inline int QWebEngineViewAccessible::indexOfChild(const QAccessibleInterface *c) const
{
    if (child(0) && c == child(0))
        return 0;
    return -1;
}

//  from ../qtwebengine/src/webenginewidgets/qwebengine_accessible.cpp, line 55, as _ZNK24QWebEngineViewAccessible4viewEv
inline QWebEngineView *QWebEngineViewAccessible::view() const
{
    return static_cast<QWebEngineView *>(object());
}
//  -----------------------------------------------------------------------

//  bool QWebEngineViewAccessible::isValid() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK24QWebEngineViewAccessible7isValidEv(
    const QWebEngineViewAccessible *self) {
  return self->isValid();
}

//  QAccessibleInterface *QWebEngineViewAccessible::focusChild() const
extern "C" Q_DECL_EXPORT
QAccessibleInterface *ritual_ZNK24QWebEngineViewAccessible10focusChildEv(
    const QWebEngineViewAccessible *self) {
  return self->focusChild();
}

//  int QWebEngineViewAccessible::childCount() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK24QWebEngineViewAccessible10childCountEv(
    const QWebEngineViewAccessible *self) {
  return self->childCount();
}

//  QAccessibleInterface *QWebEngineViewAccessible::child(int index) const
extern "C" Q_DECL_EXPORT
QAccessibleInterface *ritual_ZNK24QWebEngineViewAccessible5childEi(
    const QWebEngineViewAccessible *self,
    int index) {
  return self->child(index);
}

//  int QWebEngineViewAccessible::indexOfChild(const QAccessibleInterface
//      *child) const
extern "C" Q_DECL_EXPORT
int ritual_ZNK24QWebEngineViewAccessible12indexOfChildEPK20QAccessibleInterface(
    const QWebEngineViewAccessible *self,
    const QAccessibleInterface *child) {
  return self->indexOfChild(child);
}

//  QWebEngineView *QWebEngineViewAccessible::view() const
extern "C" Q_DECL_EXPORT
QWebEngineView *ritual_ZNK24QWebEngineViewAccessible4viewEv(
    const QWebEngineViewAccessible *self) {
  return self->view();
}

//  QAccessibleInterface *QWebEngineViewAccessible::focusChild() const
extern "C" Q_DECL_EXPORT
QAccessibleInterface *ritual_own_ZNK24QWebEngineViewAccessible10focusChildEv(
    const QWebEngineViewAccessible *self) {
  return self->QWebEngineViewAccessible::focusChild();
}

//  int QWebEngineViewAccessible::childCount() const
extern "C" Q_DECL_EXPORT
int ritual_own_ZNK24QWebEngineViewAccessible10childCountEv(
    const QWebEngineViewAccessible *self) {
  return self->QWebEngineViewAccessible::childCount();
}

//  int QWebEngineViewAccessible::indexOfChild(const QAccessibleInterface
//      *child) const
extern "C" Q_DECL_EXPORT
int ritual_own_ZNK24QWebEngineViewAccessible12indexOfChildEPK20QAccessibleInterface(
    const QWebEngineViewAccessible *self,
    const QAccessibleInterface *child) {
  return self->QWebEngineViewAccessible::indexOfChild(child);
}

//  Added by hand on 2026-11-30: the constructor, and isValid and child,
//  the two functions of the table of virtual functions this file did
//  not have, from qwebengine_accessible.cpp.

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  The constructor is as Qt wrote it, with the word 'inline' put
//  before it. Taken by hand.

//  from ../qtwebengine/src/webenginewidgets/qwebengine_accessible.cpp, line 14, as _ZN24QWebEngineViewAccessibleC1EP14QWebEngineView
inline QWebEngineViewAccessible::QWebEngineViewAccessible(QWebEngineView *o) : QAccessibleWidget(o)
{
}

//  -----------------------------------------------------------------------

//  Written by hand on 2026-11-30, in the place of Qt's isValid (line 18)
//  and child (line 41) of qwebengine_accessible.cpp, which read the
//  view's page through QWebEnginePagePrivate and its WebContentsAdapter,
//  whose headers Qt does not install. QtWebEngineWidgets gives every
//  QWebEngineView an interface of this class of its own, made in Qt's
//  library (its factory, installed with the first view), and that
//  interface runs Qt's code for these two; the copies ask it. They
//  never ask themselves: an interface found to be this one answers as
//  Qt's code does for a view without a page.

//  from ../qtwebengine/src/webenginewidgets/qwebengine_accessible.cpp, line 18, as _ZNK24QWebEngineViewAccessible7isValidEv
inline bool QWebEngineViewAccessible::isValid() const
{
    if (!QAccessibleWidget::isValid())
        return false;

    QAccessibleInterface *own = QAccessible::queryAccessibleInterface(view());
    if (!own || own == this)
        return false;

    return own->isValid();
}

//  from ../qtwebengine/src/webenginewidgets/qwebengine_accessible.cpp, line 41, as _ZNK24QWebEngineViewAccessible5childEi
inline QAccessibleInterface *QWebEngineViewAccessible::child(int index) const
{
    if (index == 0 && isValid())
        return QAccessible::queryAccessibleInterface(view())->child(0);
    return nullptr;
}

//  QWebEngineViewAccessible::QWebEngineViewAccessible(QWebEngineView *o)
extern "C" Q_DECL_EXPORT
QWebEngineViewAccessible *ritual_ZN24QWebEngineViewAccessibleC1EP14QWebEngineView(
    QWebEngineView *o) {
  return new QWebEngineViewAccessible(o);
}

#endif  // QT_CONFIG(accessibility)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(accessibility)

//  the QMetaType of QWebEngineViewAccessible, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QWebEngineViewAccessible() {
  return new QMetaType(QMetaType::fromType<QWebEngineViewAccessible>());
}

#endif  // QT_CONFIG(accessibility)
