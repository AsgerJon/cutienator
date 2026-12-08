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

//  from ../qtdeclarative/src/labs/stylekit/widgets/qstylekitstyle.cpp, line 1292, as _ZNK21QStyleKitStylePrivate24QQStyleKitLayoutResolved4textEv
inline const QQStyleKitTextProperties *QStyleKitStylePrivate::QQStyleKitLayoutResolved::text() const
{
    return staticProps ? staticProps->text() : nullptr;
}

//  from ../qtdeclarative/src/labs/stylekit/widgets/qstylekitstyle.cpp, line 1297, as _ZNK21QStyleKitStylePrivate24QQStyleKitLayoutResolved10backgroundEv
inline const QQStyleKitDelegateProperties *
QStyleKitStylePrivate::QQStyleKitLayoutResolved::background() const
{
    return staticProps ? staticProps->background() : nullptr;
}

//  from ../qtdeclarative/src/labs/stylekit/widgets/qstylekitstyle.cpp, line 1303, as _ZNK21QStyleKitStylePrivate24QQStyleKitLayoutResolved6handleEv
inline const QQStyleKitHandleProperties *QStyleKitStylePrivate::QQStyleKitLayoutResolved::handle() const
{
    return staticProps ? staticProps->handle() : nullptr;
}

//  from ../qtdeclarative/src/labs/stylekit/widgets/qstylekitstyle.cpp, line 1308, as _ZNK21QStyleKitStylePrivate24QQStyleKitLayoutResolved9indicatorEv
inline const QQStyleKitIndicatorWithSubTypes *
QStyleKitStylePrivate::QQStyleKitLayoutResolved::indicator() const
{
    return staticProps ? staticProps->indicator() : nullptr;
}
//  -----------------------------------------------------------------------

//  bool QStyleKitStylePrivate::QQStyleKitLayoutResolved::isValid() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK21QStyleKitStylePrivate24QQStyleKitLayoutResolved7isValidEv(
    const QStyleKitStylePrivate::QQStyleKitLayoutResolved *self) {
  return self->isValid();
}

//  const QQStyleKitTextProperties
//      *QStyleKitStylePrivate::QQStyleKitLayoutResolved::text() const
extern "C" Q_DECL_EXPORT
const QQStyleKitTextProperties *ritual_ZNK21QStyleKitStylePrivate24QQStyleKitLayoutResolved4textEv(
    const QStyleKitStylePrivate::QQStyleKitLayoutResolved *self) {
  return self->text();
}

//  const QQStyleKitDelegateProperties
//      *QStyleKitStylePrivate::QQStyleKitLayoutResolved::background() const
extern "C" Q_DECL_EXPORT
const QQStyleKitDelegateProperties *ritual_ZNK21QStyleKitStylePrivate24QQStyleKitLayoutResolved10backgroundEv(
    const QStyleKitStylePrivate::QQStyleKitLayoutResolved *self) {
  return self->background();
}

//  const QQStyleKitHandleProperties
//      *QStyleKitStylePrivate::QQStyleKitLayoutResolved::handle() const
extern "C" Q_DECL_EXPORT
const QQStyleKitHandleProperties *ritual_ZNK21QStyleKitStylePrivate24QQStyleKitLayoutResolved6handleEv(
    const QStyleKitStylePrivate::QQStyleKitLayoutResolved *self) {
  return self->handle();
}

//  const QQStyleKitIndicatorWithSubTypes
//      *QStyleKitStylePrivate::QQStyleKitLayoutResolved::indicator() const
extern "C" Q_DECL_EXPORT
const QQStyleKitIndicatorWithSubTypes *ritual_ZNK21QStyleKitStylePrivate24QQStyleKitLayoutResolved9indicatorEv(
    const QStyleKitStylePrivate::QQStyleKitLayoutResolved *self) {
  return self->indicator();
}

//  QFont QStyleKitStylePrivate::QQStyleKitLayoutResolved::font() const
extern "C" Q_DECL_EXPORT
QFont *ritual_ZNK21QStyleKitStylePrivate24QQStyleKitLayoutResolved4fontEv(
    const QStyleKitStylePrivate::QQStyleKitLayoutResolved *self) {
  return new QFont(self->font());
}

//  QStyleKitStylePrivate::QQStyleKitLayoutResolved::QQStyleKitLayoutResolved
//      ()
extern "C" Q_DECL_EXPORT
QStyleKitStylePrivate::QQStyleKitLayoutResolved *ritual_ZN21QStyleKitStylePrivate24QQStyleKitLayoutResolvedC1Ev() {
  return new QStyleKitStylePrivate::QQStyleKitLayoutResolved();
}

//  reads the data member const ControlMetrics *
//      QStyleKitStylePrivate::QQStyleKitLayoutResolved::metrics
extern "C" Q_DECL_EXPORT
const QStyleKitStylePrivate::ControlMetrics *ritual_get_21QStyleKitStylePrivate24QQStyleKitLayoutResolved7metrics(
    QStyleKitStylePrivate::QQStyleKitLayoutResolved *self) {
  return self->metrics;
}

//  writes the data member const ControlMetrics *
//      QStyleKitStylePrivate::QQStyleKitLayoutResolved::metrics
extern "C" Q_DECL_EXPORT
void ritual_set_21QStyleKitStylePrivate24QQStyleKitLayoutResolved7metrics(
    QStyleKitStylePrivate::QQStyleKitLayoutResolved *self,
    const QStyleKitStylePrivate::ControlMetrics *value) {
  self->metrics = value;
}

//  reads the data member const QQStyleKitControlProperties *
//      QStyleKitStylePrivate::QQStyleKitLayoutResolved::staticProps
extern "C" Q_DECL_EXPORT
const QQStyleKitControlProperties *ritual_get_21QStyleKitStylePrivate24QQStyleKitLayoutResolved11staticProps(
    QStyleKitStylePrivate::QQStyleKitLayoutResolved *self) {
  return self->staticProps;
}

//  writes the data member const QQStyleKitControlProperties *
//      QStyleKitStylePrivate::QQStyleKitLayoutResolved::staticProps
extern "C" Q_DECL_EXPORT
void ritual_set_21QStyleKitStylePrivate24QQStyleKitLayoutResolved11staticProps(
    QStyleKitStylePrivate::QQStyleKitLayoutResolved *self,
    const QQStyleKitControlProperties *value) {
  self->staticProps = value;
}

//  reads the data member QFont
//      QStyleKitStylePrivate::QQStyleKitLayoutResolved::staticFont
extern "C" Q_DECL_EXPORT
QFont *ritual_get_21QStyleKitStylePrivate24QQStyleKitLayoutResolved10staticFont(
    QStyleKitStylePrivate::QQStyleKitLayoutResolved *self) {
  return &self->staticFont;
}

//  writes the data member QFont
//      QStyleKitStylePrivate::QQStyleKitLayoutResolved::staticFont
extern "C" Q_DECL_EXPORT
void ritual_set_21QStyleKitStylePrivate24QQStyleKitLayoutResolved10staticFont(
    QStyleKitStylePrivate::QQStyleKitLayoutResolved *self,
    const QFont *value) {
  self->staticFont = *value;
}

#endif  // 1

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if 1

//  QStyleKitStylePrivate::QQStyleKitLayoutResolved::~QQStyleKitLayoutResolve
//      d()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QStyleKitStylePrivate24QQStyleKitLayoutResolvedD1Ev(
    QStyleKitStylePrivate::QQStyleKitLayoutResolved *self) {
  delete self;
}

#endif  // 1

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if 1

//  the QMetaType of QStyleKitStylePrivate::QQStyleKitLayoutResolved, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QStyleKitStylePrivate_QQStyleKitLayoutResolved() {
  return new QMetaType(QMetaType::fromType<QStyleKitStylePrivate::QQStyleKitLayoutResolved>());
}

#endif  // 1
