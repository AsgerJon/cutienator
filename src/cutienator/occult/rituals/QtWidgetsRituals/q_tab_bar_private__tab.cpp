//  Written by dev_tooling.RitualGenerator from the records of
//  QtWidgets/6.12.0/QtWidgets/private/qtabbar_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtCore/qglobal.h>
#include <QtWidgets/qtwidgetsglobal.h>
#include <QtWidgets/private/qtwidgetsglobal_p.h>
#if QT_CONFIG(tabbar)
#if QT_CONFIG(tabbar)
#include <QtWidgets/private/qtwidgetsglobal_p.h>
#include <QtWidgets/QtWidgets>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtWidgets/private/qtabbar_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/qicon.h>
#include <QtCore/qstring.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtWidgets/private/qlayoutengine_p.h>
#if QT_CONFIG(itemviews)
#include <QtWidgets/qabstractitemdelegate.h>
#endif
#include <QtWidgets/qapplication.h>
#include <QtGui/qevent.h>
#include <QtGui/qpainter.h>
#include <QtWidgets/qstyle.h>
#include <QtWidgets/qstyleoption.h>
#include <QtWidgets/qstylepainter.h>
#if QT_CONFIG(tabwidget)
#include <QtWidgets/qtabwidget.h>
#endif
#if QT_CONFIG(tooltip)
#include <QtWidgets/qtooltip.h>
#endif
#if QT_CONFIG(whatsthis)
#include <QtWidgets/qwhatsthis.h>
#endif
#include <QtGui/private/qtextengine_p.h>
#if QT_CONFIG(accessibility)
#include <QtGui/qaccessible.h>
#endif
#ifdef Q_OS_MACOS
#include <QtGui/qpa/qplatformnativeinterface.h>
#endif
#include <QtWidgets/qmainwindow.h>
#include <QtWidgets/private/qmainwindowlayout_p.h>
#include <QtCore/qdebug.h>
#include <QtWidgets/private/qapplication_p.h>
#include <QtWidgets/private/qtabbar_p.h>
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

//  from src/widgets/widgets/qtabbar.cpp, line 2979, as _ZN14QTabBarPrivate3Tab15TabBarAnimation18updateCurrentValueERK8QVariant
#if QT_CONFIG(animation)
inline void QTabBarPrivate::Tab::TabBarAnimation::updateCurrentValue(const QVariant &current)
{
    priv->moveTab(priv->tabList.indexOf(tab), current.toInt());
}
#endif  // QT_CONFIG(animation)

//  from src/widgets/widgets/qtabbar.cpp, line 2984, as _ZN14QTabBarPrivate3Tab15TabBarAnimation11updateStateEN18QAbstractAnimation5StateES3_
#if QT_CONFIG(animation)
inline void QTabBarPrivate::Tab::TabBarAnimation::updateState(QAbstractAnimation::State newState, QAbstractAnimation::State)
{
    if (newState == Stopped) priv->moveTabFinished(priv->tabList.indexOf(tab));
}
#endif  // QT_CONFIG(animation)
//  -----------------------------------------------------------------------

//  QTabBarPrivate::Tab::Tab(const QIcon &ico, const QString &txt)
extern "C" Q_DECL_EXPORT
QTabBarPrivate::Tab *ritual_ZN14QTabBarPrivate3TabC1ERK5QIconRK7QString(
    const QIcon *ico,
    const QString *txt) {
  return new QTabBarPrivate::Tab(*ico, *txt);
}

#if QT_CONFIG(animation)
//  void QTabBarPrivate::Tab::startAnimation(QTabBarPrivate *priv, int
//      duration)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QTabBarPrivate3Tab14startAnimationEPS_i(
    QTabBarPrivate::Tab *self,
    QTabBarPrivate *priv,
    int duration) {
  self->startAnimation(priv, duration);
}
#endif  // QT_CONFIG(animation)

#endif  // QT_CONFIG(tabbar)
#endif  // QT_CONFIG(tabbar)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(tabbar)
#if QT_CONFIG(tabbar)
#include <QtCore/qrect.h>
#include <QtGui/qcolor.h>
#include <QtCore/qvariant.h>
#include <QtCore/qlist.h>

//  reads the data member QString QTabBarPrivate::Tab::text
extern "C" Q_DECL_EXPORT
QString *ritual_get_14QTabBarPrivate3Tab4text(QTabBarPrivate::Tab *self) {
  return new QString(self->text);
}

//  writes the data member QString QTabBarPrivate::Tab::text
extern "C" Q_DECL_EXPORT
void ritual_set_14QTabBarPrivate3Tab4text(
    QTabBarPrivate::Tab *self,
    const QString *value) {
  self->text = *value;
}

#if QT_CONFIG(tooltip)
//  reads the data member QString QTabBarPrivate::Tab::toolTip
extern "C" Q_DECL_EXPORT
QString *ritual_get_14QTabBarPrivate3Tab7toolTip(QTabBarPrivate::Tab *self) {
  return new QString(self->toolTip);
}
#endif  // QT_CONFIG(tooltip)

#if QT_CONFIG(tooltip)
//  writes the data member QString QTabBarPrivate::Tab::toolTip
extern "C" Q_DECL_EXPORT
void ritual_set_14QTabBarPrivate3Tab7toolTip(
    QTabBarPrivate::Tab *self,
    const QString *value) {
  self->toolTip = *value;
}
#endif  // QT_CONFIG(tooltip)

#if QT_CONFIG(whatsthis)
//  reads the data member QString QTabBarPrivate::Tab::whatsThis
extern "C" Q_DECL_EXPORT
QString *ritual_get_14QTabBarPrivate3Tab9whatsThis(
    QTabBarPrivate::Tab *self) {
  return new QString(self->whatsThis);
}
#endif  // QT_CONFIG(whatsthis)

#if QT_CONFIG(whatsthis)
//  writes the data member QString QTabBarPrivate::Tab::whatsThis
extern "C" Q_DECL_EXPORT
void ritual_set_14QTabBarPrivate3Tab9whatsThis(
    QTabBarPrivate::Tab *self,
    const QString *value) {
  self->whatsThis = *value;
}
#endif  // QT_CONFIG(whatsthis)

#if QT_CONFIG(accessibility)
//  reads the data member QString QTabBarPrivate::Tab::accessibleName
extern "C" Q_DECL_EXPORT
QString *ritual_get_14QTabBarPrivate3Tab14accessibleName(
    QTabBarPrivate::Tab *self) {
  return new QString(self->accessibleName);
}
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
//  writes the data member QString QTabBarPrivate::Tab::accessibleName
extern "C" Q_DECL_EXPORT
void ritual_set_14QTabBarPrivate3Tab14accessibleName(
    QTabBarPrivate::Tab *self,
    const QString *value) {
  self->accessibleName = *value;
}
#endif  // QT_CONFIG(accessibility)

//  reads the data member QIcon QTabBarPrivate::Tab::icon
extern "C" Q_DECL_EXPORT
QIcon *ritual_get_14QTabBarPrivate3Tab4icon(QTabBarPrivate::Tab *self) {
  return &self->icon;
}

//  writes the data member QIcon QTabBarPrivate::Tab::icon
extern "C" Q_DECL_EXPORT
void ritual_set_14QTabBarPrivate3Tab4icon(
    QTabBarPrivate::Tab *self,
    const QIcon *value) {
  self->icon = *value;
}

//  reads the data member QRect QTabBarPrivate::Tab::rect
extern "C" Q_DECL_EXPORT
QRect *ritual_get_14QTabBarPrivate3Tab4rect(QTabBarPrivate::Tab *self) {
  return &self->rect;
}

//  writes the data member QRect QTabBarPrivate::Tab::rect
extern "C" Q_DECL_EXPORT
void ritual_set_14QTabBarPrivate3Tab4rect(
    QTabBarPrivate::Tab *self,
    const QRect *value) {
  self->rect = *value;
}

//  reads the data member QRect QTabBarPrivate::Tab::minRect
extern "C" Q_DECL_EXPORT
QRect *ritual_get_14QTabBarPrivate3Tab7minRect(QTabBarPrivate::Tab *self) {
  return &self->minRect;
}

//  writes the data member QRect QTabBarPrivate::Tab::minRect
extern "C" Q_DECL_EXPORT
void ritual_set_14QTabBarPrivate3Tab7minRect(
    QTabBarPrivate::Tab *self,
    const QRect *value) {
  self->minRect = *value;
}

//  reads the data member QRect QTabBarPrivate::Tab::maxRect
extern "C" Q_DECL_EXPORT
QRect *ritual_get_14QTabBarPrivate3Tab7maxRect(QTabBarPrivate::Tab *self) {
  return &self->maxRect;
}

//  writes the data member QRect QTabBarPrivate::Tab::maxRect
extern "C" Q_DECL_EXPORT
void ritual_set_14QTabBarPrivate3Tab7maxRect(
    QTabBarPrivate::Tab *self,
    const QRect *value) {
  self->maxRect = *value;
}

//  reads the data member QColor QTabBarPrivate::Tab::textColor
extern "C" Q_DECL_EXPORT
QColor *ritual_get_14QTabBarPrivate3Tab9textColor(
    QTabBarPrivate::Tab *self) {
  return &self->textColor;
}

//  writes the data member QColor QTabBarPrivate::Tab::textColor
extern "C" Q_DECL_EXPORT
void ritual_set_14QTabBarPrivate3Tab9textColor(
    QTabBarPrivate::Tab *self,
    const QColor *value) {
  self->textColor = *value;
}

//  reads the data member QVariant QTabBarPrivate::Tab::data
extern "C" Q_DECL_EXPORT
QVariant *ritual_get_14QTabBarPrivate3Tab4data(QTabBarPrivate::Tab *self) {
  return &self->data;
}

//  writes the data member QVariant QTabBarPrivate::Tab::data
extern "C" Q_DECL_EXPORT
void ritual_set_14QTabBarPrivate3Tab4data(
    QTabBarPrivate::Tab *self,
    const QVariant *value) {
  self->data = *value;
}

//  reads the data member QWidget * QTabBarPrivate::Tab::leftWidget
extern "C" Q_DECL_EXPORT
QWidget *ritual_get_14QTabBarPrivate3Tab10leftWidget(
    QTabBarPrivate::Tab *self) {
  return self->leftWidget;
}

//  writes the data member QWidget * QTabBarPrivate::Tab::leftWidget
extern "C" Q_DECL_EXPORT
void ritual_set_14QTabBarPrivate3Tab10leftWidget(
    QTabBarPrivate::Tab *self,
    QWidget *value) {
  self->leftWidget = value;
}

//  reads the data member QWidget * QTabBarPrivate::Tab::rightWidget
extern "C" Q_DECL_EXPORT
QWidget *ritual_get_14QTabBarPrivate3Tab11rightWidget(
    QTabBarPrivate::Tab *self) {
  return self->rightWidget;
}

//  writes the data member QWidget * QTabBarPrivate::Tab::rightWidget
extern "C" Q_DECL_EXPORT
void ritual_set_14QTabBarPrivate3Tab11rightWidget(
    QTabBarPrivate::Tab *self,
    QWidget *value) {
  self->rightWidget = value;
}

//  reads the data member int QTabBarPrivate::Tab::shortcutId
extern "C" Q_DECL_EXPORT
int ritual_get_14QTabBarPrivate3Tab10shortcutId(QTabBarPrivate::Tab *self) {
  return self->shortcutId;
}

//  writes the data member int QTabBarPrivate::Tab::shortcutId
extern "C" Q_DECL_EXPORT
void ritual_set_14QTabBarPrivate3Tab10shortcutId(
    QTabBarPrivate::Tab *self,
    int value) {
  self->shortcutId = value;
}

//  reads the data member int QTabBarPrivate::Tab::lastTab
extern "C" Q_DECL_EXPORT
int ritual_get_14QTabBarPrivate3Tab7lastTab(QTabBarPrivate::Tab *self) {
  return self->lastTab;
}

//  writes the data member int QTabBarPrivate::Tab::lastTab
extern "C" Q_DECL_EXPORT
void ritual_set_14QTabBarPrivate3Tab7lastTab(
    QTabBarPrivate::Tab *self,
    int value) {
  self->lastTab = value;
}

//  reads the data member int QTabBarPrivate::Tab::dragOffset
extern "C" Q_DECL_EXPORT
int ritual_get_14QTabBarPrivate3Tab10dragOffset(QTabBarPrivate::Tab *self) {
  return self->dragOffset;
}

//  writes the data member int QTabBarPrivate::Tab::dragOffset
extern "C" Q_DECL_EXPORT
void ritual_set_14QTabBarPrivate3Tab10dragOffset(
    QTabBarPrivate::Tab *self,
    int value) {
  self->dragOffset = value;
}

//  reads the data member uint QTabBarPrivate::Tab::enabled
extern "C" Q_DECL_EXPORT
uint ritual_get_14QTabBarPrivate3Tab7enabled(QTabBarPrivate::Tab *self) {
  return self->enabled;
}

//  writes the data member uint QTabBarPrivate::Tab::enabled
extern "C" Q_DECL_EXPORT
void ritual_set_14QTabBarPrivate3Tab7enabled(
    QTabBarPrivate::Tab *self,
    uint value) {
  self->enabled = value;
}

//  reads the data member uint QTabBarPrivate::Tab::visible
extern "C" Q_DECL_EXPORT
uint ritual_get_14QTabBarPrivate3Tab7visible(QTabBarPrivate::Tab *self) {
  return self->visible;
}

//  writes the data member uint QTabBarPrivate::Tab::visible
extern "C" Q_DECL_EXPORT
void ritual_set_14QTabBarPrivate3Tab7visible(
    QTabBarPrivate::Tab *self,
    uint value) {
  self->visible = value;
}

//  reads the data member uint QTabBarPrivate::Tab::measuringMinimum
extern "C" Q_DECL_EXPORT
uint ritual_get_14QTabBarPrivate3Tab16measuringMinimum(
    QTabBarPrivate::Tab *self) {
  return self->measuringMinimum;
}

//  writes the data member uint QTabBarPrivate::Tab::measuringMinimum
extern "C" Q_DECL_EXPORT
void ritual_set_14QTabBarPrivate3Tab16measuringMinimum(
    QTabBarPrivate::Tab *self,
    uint value) {
  self->measuringMinimum = value;
}

//  QList<QTabBarPrivate::Tab *>::QList()
extern "C" Q_DECL_EXPORT
QList<QTabBarPrivate::Tab *> *ritual_list_make_QTabBarPrivate__Tab_ptr() {
  return new QList<QTabBarPrivate::Tab *>();
}

//  void QList<QTabBarPrivate::Tab *>::append(const QTabBarPrivate::Tab *
//      &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QTabBarPrivate__Tab_ptr(
    QList<QTabBarPrivate::Tab *> *self,
    QTabBarPrivate::Tab *element) {
  self->append(element);
}

//  qsizetype QList<QTabBarPrivate::Tab *>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QTabBarPrivate__Tab_ptr(
    const QList<QTabBarPrivate::Tab *> *self) {
  return self->size();
}

//  const QTabBarPrivate::Tab * &QList<QTabBarPrivate::Tab *>::at(qsizetype
//      i) const
extern "C" Q_DECL_EXPORT
QTabBarPrivate::Tab *ritual_list_at_QTabBarPrivate__Tab_ptr(
    const QList<QTabBarPrivate::Tab *> *self,
    long long index) {
  return self->at(index);
}

//  QList<QTabBarPrivate::Tab *>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QTabBarPrivate__Tab_ptr(
    QList<QTabBarPrivate::Tab *> *self) {
  delete self;
}

#endif  // QT_CONFIG(tabbar)
#endif  // QT_CONFIG(tabbar)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(tabbar)
#if QT_CONFIG(tabbar)

//  the QMetaType of QTabBarPrivate::Tab, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QTabBarPrivate_Tab() {
  return new QMetaType(QMetaType::fromType<QTabBarPrivate::Tab>());
}

//  the QMetaType of QList<QTabBarPrivate::Tab *>, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QTabBarPrivate__Tab_ptr() {
  return new QMetaType(QMetaType::fromType<QList<QTabBarPrivate::Tab *>>());
}

//  the QMetaSequence of QList<QTabBarPrivate::Tab *>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QTabBarPrivate__Tab_ptr() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QTabBarPrivate::Tab *>>());
}

#endif  // QT_CONFIG(tabbar)
#endif  // QT_CONFIG(tabbar)
