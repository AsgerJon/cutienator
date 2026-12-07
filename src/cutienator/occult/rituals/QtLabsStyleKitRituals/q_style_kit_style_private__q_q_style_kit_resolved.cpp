//  Written by dev_tooling.RitualGenerator from the records of
//  QtLabsStyleKit/6.12.0/QtLabsStyleKit/private/qstylekitstyle_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtLabsStyleKit/qtlabsstylekitexports.h>
#include <QtLabsStyleKit/private/qqstylekitglobal_p.h>
#if 1
#include <QtLabsStyleKit/private/qqstylekitglobal_p.h>
#include <QtLabsStyleKit/QtLabsStyleKit>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtLabsStyleKit/private/qstylekitstyle_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/qfont.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtLabsStyleKit/qstylekitstyle.h>
#include <QtLabsStyleKit/private/qstylekitstyle_p.h>
#include <QtWidgets/qstyleoption.h>
#include <QtWidgets/qstyle.h>
#include <QtWidgets/qapplication.h>
#if QT_CONFIG(scrollarea)
#  include <QtWidgets/qabstractscrollarea.h>
#endif
#if QT_CONFIG(itemviews)
#  include <QtWidgets/qabstractitemview.h>
#endif
#if QT_CONFIG(lineedit)
#  include <QtWidgets/qlineedit.h>
#endif
#if QT_CONFIG(pushbutton)
#  include <QtWidgets/qpushbutton.h>
#endif
#if QT_CONFIG(checkbox)
#  include <QtWidgets/qcheckbox.h>
#endif
#if QT_CONFIG(radiobutton)
#  include <QtWidgets/qradiobutton.h>
#endif
#if QT_CONFIG(combobox)
#  include <QtWidgets/qcombobox.h>
#endif
#if QT_CONFIG(slider)
#  include <QtWidgets/qslider.h>
#endif
#if QT_CONFIG(scrollbar)
#  include <QtWidgets/qscrollbar.h>
#endif
#if QT_CONFIG(spinbox)
#  include <QtWidgets/qspinbox.h>
#endif
#if QT_CONFIG(progressbar)
#  include <QtWidgets/qprogressbar.h>
#endif
#if QT_CONFIG(textedit)
#  include <QtWidgets/qtextedit.h>
#  include <QtWidgets/qplaintextedit.h>
#endif
#if QT_CONFIG(tabbar)
#  include <QtWidgets/qtabbar.h>
#endif
#if QT_CONFIG(tabwidget)
#  include <QtWidgets/qtabwidget.h>
#endif
#if QT_CONFIG(toolbar)
#  include <QtWidgets/qtoolbar.h>
#endif
#if QT_CONFIG(toolbutton)
#  include <QtWidgets/qtoolbutton.h>
#endif
#if QT_CONFIG(groupbox)
#  include <QtWidgets/qgroupbox.h>
#endif
#if QT_CONFIG(menu)
#  include <QtWidgets/qmenu.h>
#  include <QtWidgets/qmenubar.h>
#endif
#if QT_CONFIG(label)
#  include <QtWidgets/qlabel.h>
#endif
#include <QtWidgets/private/qwidget_p.h>
#include <QtCore/private/qobject_p.h>
#include <QtGui/qpainter.h>
#include <QtGui/qpainterpath.h>
#include <QtGui/qpainterstateguard.h>
#include <QtGui/qstylehints.h>
#include <QtCore/qloggingcategory.h>
#include <QtCore/qnumeric.h>
#include <QtQml/private/qqmlcomponent_p.h>
#include <QtQml/qqmlengine.h>
#include <QtQuick/private/qquicktransition_p.h>
#include <QtLabsStyleKit/private/qqstylekit_p.h>
#include <QtLabsStyleKit/private/qqstylekitcontrolproperties_p.h>
#include <QtLabsStyleKit/private/qqstylekitstyle_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qtdeclarative/src/labs/stylekit/widgets/qstylekitstyle.cpp, line 1208, as _ZNK21QStyleKitStylePrivate18QQStyleKitResolved4textEv
inline const QQStyleKitTextProperties *QStyleKitStylePrivate::QQStyleKitResolved::text() const
{
    return reader ? reader->text() : nullptr;
}

//  from ../qtdeclarative/src/labs/stylekit/widgets/qstylekitstyle.cpp, line 1213, as _ZNK21QStyleKitStylePrivate18QQStyleKitResolved10backgroundEv
inline const QQStyleKitDelegateProperties *QStyleKitStylePrivate::QQStyleKitResolved::background() const
{
    return reader ? reader->background() : nullptr;
}

//  from ../qtdeclarative/src/labs/stylekit/widgets/qstylekitstyle.cpp, line 1218, as _ZNK21QStyleKitStylePrivate18QQStyleKitResolved6handleEv
inline const QQStyleKitHandleProperties *QStyleKitStylePrivate::QQStyleKitResolved::handle() const
{
    return reader ? reader->handle() : nullptr;
}

//  from ../qtdeclarative/src/labs/stylekit/widgets/qstylekitstyle.cpp, line 1223, as _ZNK21QStyleKitStylePrivate18QQStyleKitResolved9indicatorEv
inline const QQStyleKitIndicatorWithSubTypes *QStyleKitStylePrivate::QQStyleKitResolved::indicator() const
{
    return reader ? reader->indicator() : nullptr;
}

//  from ../qtdeclarative/src/labs/stylekit/widgets/qstylekitstyle.cpp, line 1228, as _ZNK21QStyleKitStylePrivate18QQStyleKitResolved4fontEv
inline QFont QStyleKitStylePrivate::QQStyleKitResolved::font() const
{
    return reader ? reader->font() : QFont();
}
//  -----------------------------------------------------------------------

//  bool QStyleKitStylePrivate::QQStyleKitResolved::isValid() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK21QStyleKitStylePrivate18QQStyleKitResolved7isValidEv(
    const QStyleKitStylePrivate::QQStyleKitResolved *self) {
  return self->isValid();
}

//  const QQStyleKitTextProperties
//      *QStyleKitStylePrivate::QQStyleKitResolved::text() const
extern "C" Q_DECL_EXPORT
const QQStyleKitTextProperties *ritual_ZNK21QStyleKitStylePrivate18QQStyleKitResolved4textEv(
    const QStyleKitStylePrivate::QQStyleKitResolved *self) {
  return self->text();
}

//  const QQStyleKitDelegateProperties
//      *QStyleKitStylePrivate::QQStyleKitResolved::background() const
extern "C" Q_DECL_EXPORT
const QQStyleKitDelegateProperties *ritual_ZNK21QStyleKitStylePrivate18QQStyleKitResolved10backgroundEv(
    const QStyleKitStylePrivate::QQStyleKitResolved *self) {
  return self->background();
}

//  const QQStyleKitHandleProperties
//      *QStyleKitStylePrivate::QQStyleKitResolved::handle() const
extern "C" Q_DECL_EXPORT
const QQStyleKitHandleProperties *ritual_ZNK21QStyleKitStylePrivate18QQStyleKitResolved6handleEv(
    const QStyleKitStylePrivate::QQStyleKitResolved *self) {
  return self->handle();
}

//  const QQStyleKitIndicatorWithSubTypes
//      *QStyleKitStylePrivate::QQStyleKitResolved::indicator() const
extern "C" Q_DECL_EXPORT
const QQStyleKitIndicatorWithSubTypes *ritual_ZNK21QStyleKitStylePrivate18QQStyleKitResolved9indicatorEv(
    const QStyleKitStylePrivate::QQStyleKitResolved *self) {
  return self->indicator();
}

//  QFont QStyleKitStylePrivate::QQStyleKitResolved::font() const
extern "C" Q_DECL_EXPORT
QFont *ritual_ZNK21QStyleKitStylePrivate18QQStyleKitResolved4fontEv(
    const QStyleKitStylePrivate::QQStyleKitResolved *self) {
  return new QFont(self->font());
}

//  QStyleKitStylePrivate::QQStyleKitResolved::QQStyleKitResolved()
extern "C" Q_DECL_EXPORT
QStyleKitStylePrivate::QQStyleKitResolved *ritual_ZN21QStyleKitStylePrivate18QQStyleKitResolvedC1Ev() {
  return new QStyleKitStylePrivate::QQStyleKitResolved();
}

//  reads the data member const QQStyleKitReader *
//      QStyleKitStylePrivate::QQStyleKitResolved::reader
extern "C" Q_DECL_EXPORT
const QQStyleKitReader *ritual_get_21QStyleKitStylePrivate18QQStyleKitResolved6reader(
    QStyleKitStylePrivate::QQStyleKitResolved *self) {
  return self->reader;
}

//  writes the data member const QQStyleKitReader *
//      QStyleKitStylePrivate::QQStyleKitResolved::reader
extern "C" Q_DECL_EXPORT
void ritual_set_21QStyleKitStylePrivate18QQStyleKitResolved6reader(
    QStyleKitStylePrivate::QQStyleKitResolved *self,
    const QQStyleKitReader *value) {
  self->reader = value;
}

//  reads the data member const ControlMetrics *
//      QStyleKitStylePrivate::QQStyleKitResolved::metrics
extern "C" Q_DECL_EXPORT
const QStyleKitStylePrivate::ControlMetrics *ritual_get_21QStyleKitStylePrivate18QQStyleKitResolved7metrics(
    QStyleKitStylePrivate::QQStyleKitResolved *self) {
  return self->metrics;
}

//  writes the data member const ControlMetrics *
//      QStyleKitStylePrivate::QQStyleKitResolved::metrics
extern "C" Q_DECL_EXPORT
void ritual_set_21QStyleKitStylePrivate18QQStyleKitResolved7metrics(
    QStyleKitStylePrivate::QQStyleKitResolved *self,
    const QStyleKitStylePrivate::ControlMetrics *value) {
  self->metrics = value;
}

//  reads the data member const QWidget *
//      QStyleKitStylePrivate::QQStyleKitResolved::widget
extern "C" Q_DECL_EXPORT
const QWidget *ritual_get_21QStyleKitStylePrivate18QQStyleKitResolved6widget(
    QStyleKitStylePrivate::QQStyleKitResolved *self) {
  return self->widget;
}

//  writes the data member const QWidget *
//      QStyleKitStylePrivate::QQStyleKitResolved::widget
extern "C" Q_DECL_EXPORT
void ritual_set_21QStyleKitStylePrivate18QQStyleKitResolved6widget(
    QStyleKitStylePrivate::QQStyleKitResolved *self,
    const QWidget *value) {
  self->widget = value;
}

#endif  // 1

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if 1

//  QStyleKitStylePrivate::QQStyleKitResolved::~QQStyleKitResolved()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QStyleKitStylePrivate18QQStyleKitResolvedD1Ev(
    QStyleKitStylePrivate::QQStyleKitResolved *self) {
  delete self;
}

#endif  // 1

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if 1

//  the QMetaType of QStyleKitStylePrivate::QQStyleKitResolved, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QStyleKitStylePrivate_QQStyleKitResolved() {
  return new QMetaType(QMetaType::fromType<QStyleKitStylePrivate::QQStyleKitResolved>());
}

#endif  // 1
