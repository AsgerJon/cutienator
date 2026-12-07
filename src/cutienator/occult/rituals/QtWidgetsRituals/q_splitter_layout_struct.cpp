//  Written by dev_tooling.RitualGenerator from the records of
//  QtWidgets/6.12.0/QtWidgets/private/qsplitter_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtWidgets/qtwidgetsglobal.h>
#include <QtWidgets/private/qtwidgetsglobal_p.h>
#if QT_CONFIG(splitter)
#if QT_CONFIG(splitter)
#include <QtWidgets/private/qtwidgetsglobal_p.h>
#include <QtWidgets/QtWidgets>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtWidgets/private/qsplitter_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qsize.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtWidgets/qsplitter.h>
#include <QtWidgets/qapplication.h>
#include <QtGui/qcursor.h>
#include <QtWidgets/qdrawutil.h>
#include <QtGui/qevent.h>
#include <QtWidgets/qlayout.h>
#include <QtCore/qlist.h>
#include <QtGui/qpainter.h>
#if QT_CONFIG(rubberband)
#include <QtWidgets/qrubberband.h>
#endif
#include <QtWidgets/qstyle.h>
#include <QtWidgets/qstyleoption.h>
#include <QtCore/qtextstream.h>
#include <QtCore/qvarlengtharray.h>
#include <QtWidgets/private/qlayoutengine_p.h>
#include <QtWidgets/private/qsplitter_p.h>
#include <QtCore/qdebug.h>
#include <ctype.h>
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

//  from src/widgets/widgets/qsplitter.cpp, line 327, as _ZN21QSplitterLayoutStruct13getWidgetSizeEN2Qt11OrientationE
inline int QSplitterLayoutStruct::getWidgetSize(Qt::Orientation orient)
{
    if (sizer == -1) {
        QSize s = widget->sizeHint();
        const int presizer = pick(s, orient);
        const int realsize = pick(widget->size(), orient);
        if (!s.isValid() || (widget->testAttribute(Qt::WA_Resized) && (realsize > presizer))) {
            sizer = pick(widget->size(), orient);
        } else {
            sizer = presizer;
        }
        QSizePolicy p = widget->sizePolicy();
        int sf = (orient == Qt::Horizontal) ? p.horizontalStretch() : p.verticalStretch();
        if (sf > 1)
            sizer *= sf;
    }
    return sizer;
}

//  from src/widgets/widgets/qsplitter.cpp, line 346, as _ZN21QSplitterLayoutStruct13getHandleSizeEN2Qt11OrientationE
inline int QSplitterLayoutStruct::getHandleSize(Qt::Orientation orient)
{
    return pick(handle->sizeHint(), orient);
}
//  -----------------------------------------------------------------------

//  QSplitterLayoutStruct::QSplitterLayoutStruct()
extern "C" Q_DECL_EXPORT
QSplitterLayoutStruct *ritual_ZN21QSplitterLayoutStructC1Ev() {
  return new QSplitterLayoutStruct();
}

//  QSplitterLayoutStruct::~QSplitterLayoutStruct()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QSplitterLayoutStructD1Ev(QSplitterLayoutStruct *self) {
  delete self;
}

//  int QSplitterLayoutStruct::getWidgetSize(Qt::Orientation orient)
extern "C" Q_DECL_EXPORT
int ritual_ZN21QSplitterLayoutStruct13getWidgetSizeEN2Qt11OrientationE(
    QSplitterLayoutStruct *self,
    Qt::Orientation orient) {
  return self->getWidgetSize(orient);
}

//  int QSplitterLayoutStruct::getHandleSize(Qt::Orientation orient)
extern "C" Q_DECL_EXPORT
int ritual_ZN21QSplitterLayoutStruct13getHandleSizeEN2Qt11OrientationE(
    QSplitterLayoutStruct *self,
    Qt::Orientation orient) {
  return self->getHandleSize(orient);
}

//  int QSplitterLayoutStruct::pick(const QSize &size, Qt::Orientation
//      orient)
extern "C" Q_DECL_EXPORT
int ritual_ZN21QSplitterLayoutStruct4pickERK5QSizeN2Qt11OrientationE(
    QSplitterLayoutStruct *self,
    const QSize *size,
    Qt::Orientation orient) {
  return self->pick(*size, orient);
}

#endif  // QT_CONFIG(splitter)
#endif  // QT_CONFIG(splitter)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(splitter)
#if QT_CONFIG(splitter)
#include <QtCore/qrect.h>

//  QSplitterLayoutStruct::QSplitterLayoutStruct(const QSplitterLayoutStruct
//      &other)
extern "C" Q_DECL_EXPORT
QSplitterLayoutStruct *ritual_ZN21QSplitterLayoutStructC1ERKS_(
    const QSplitterLayoutStruct *other) {
  return new QSplitterLayoutStruct(*other);
}

//  reads the data member QRect QSplitterLayoutStruct::rect
extern "C" Q_DECL_EXPORT
QRect *ritual_get_21QSplitterLayoutStruct4rect(QSplitterLayoutStruct *self) {
  return &self->rect;
}

//  writes the data member QRect QSplitterLayoutStruct::rect
extern "C" Q_DECL_EXPORT
void ritual_set_21QSplitterLayoutStruct4rect(
    QSplitterLayoutStruct *self,
    const QRect *value) {
  self->rect = *value;
}

//  reads the data member int QSplitterLayoutStruct::sizer
extern "C" Q_DECL_EXPORT
int ritual_get_21QSplitterLayoutStruct5sizer(QSplitterLayoutStruct *self) {
  return self->sizer;
}

//  writes the data member int QSplitterLayoutStruct::sizer
extern "C" Q_DECL_EXPORT
void ritual_set_21QSplitterLayoutStruct5sizer(
    QSplitterLayoutStruct *self,
    int value) {
  self->sizer = value;
}

//  reads the data member uint QSplitterLayoutStruct::collapsed
extern "C" Q_DECL_EXPORT
uint ritual_get_21QSplitterLayoutStruct9collapsed(
    QSplitterLayoutStruct *self) {
  return self->collapsed;
}

//  writes the data member uint QSplitterLayoutStruct::collapsed
extern "C" Q_DECL_EXPORT
void ritual_set_21QSplitterLayoutStruct9collapsed(
    QSplitterLayoutStruct *self,
    uint value) {
  self->collapsed = value;
}

//  reads the data member uint QSplitterLayoutStruct::collapsible
extern "C" Q_DECL_EXPORT
uint ritual_get_21QSplitterLayoutStruct11collapsible(
    QSplitterLayoutStruct *self) {
  return self->collapsible;
}

//  writes the data member uint QSplitterLayoutStruct::collapsible
extern "C" Q_DECL_EXPORT
void ritual_set_21QSplitterLayoutStruct11collapsible(
    QSplitterLayoutStruct *self,
    uint value) {
  self->collapsible = value;
}

//  reads the data member QWidget * QSplitterLayoutStruct::widget
extern "C" Q_DECL_EXPORT
QWidget *ritual_get_21QSplitterLayoutStruct6widget(
    QSplitterLayoutStruct *self) {
  return self->widget;
}

//  writes the data member QWidget * QSplitterLayoutStruct::widget
extern "C" Q_DECL_EXPORT
void ritual_set_21QSplitterLayoutStruct6widget(
    QSplitterLayoutStruct *self,
    QWidget *value) {
  self->widget = value;
}

//  reads the data member QSplitterHandle * QSplitterLayoutStruct::handle
extern "C" Q_DECL_EXPORT
QSplitterHandle *ritual_get_21QSplitterLayoutStruct6handle(
    QSplitterLayoutStruct *self) {
  return self->handle;
}

//  writes the data member QSplitterHandle * QSplitterLayoutStruct::handle
extern "C" Q_DECL_EXPORT
void ritual_set_21QSplitterLayoutStruct6handle(
    QSplitterLayoutStruct *self,
    QSplitterHandle *value) {
  self->handle = value;
}

//  QList<QSplitterLayoutStruct *>::QList()
extern "C" Q_DECL_EXPORT
QList<QSplitterLayoutStruct *> *ritual_list_make_QSplitterLayoutStruct_ptr() {
  return new QList<QSplitterLayoutStruct *>();
}

//  void QList<QSplitterLayoutStruct *>::append(const QSplitterLayoutStruct *
//      &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QSplitterLayoutStruct_ptr(
    QList<QSplitterLayoutStruct *> *self,
    QSplitterLayoutStruct *element) {
  self->append(element);
}

//  qsizetype QList<QSplitterLayoutStruct *>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QSplitterLayoutStruct_ptr(
    const QList<QSplitterLayoutStruct *> *self) {
  return self->size();
}

//  const QSplitterLayoutStruct * &QList<QSplitterLayoutStruct
//      *>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QSplitterLayoutStruct *ritual_list_at_QSplitterLayoutStruct_ptr(
    const QList<QSplitterLayoutStruct *> *self,
    long long index) {
  return self->at(index);
}

//  QList<QSplitterLayoutStruct *>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QSplitterLayoutStruct_ptr(
    QList<QSplitterLayoutStruct *> *self) {
  delete self;
}

#endif  // QT_CONFIG(splitter)
#endif  // QT_CONFIG(splitter)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(splitter)
#if QT_CONFIG(splitter)

//  the QMetaType of QSplitterLayoutStruct, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSplitterLayoutStruct() {
  return new QMetaType(QMetaType::fromType<QSplitterLayoutStruct>());
}

//  the QMetaType of QList<QSplitterLayoutStruct *>, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QSplitterLayoutStruct_ptr() {
  return new QMetaType(QMetaType::fromType<QList<QSplitterLayoutStruct *>>());
}

//  the QMetaSequence of QList<QSplitterLayoutStruct *>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QSplitterLayoutStruct_ptr() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QSplitterLayoutStruct *>>());
}

#endif  // QT_CONFIG(splitter)
#endif  // QT_CONFIG(splitter)
