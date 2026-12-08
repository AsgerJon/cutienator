//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/private/qcssparser_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtGui/qtguiglobal.h>
#include <QtGui/private/qtguiglobal_p.h>
#if QT_CONFIG(cssparser)
#if !defined(QT_NO_CSSPARSER)
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/private/qcssparser_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QCss::BackgroundData::~BackgroundData()
extern "C" Q_DECL_EXPORT
void ritual_ZN4QCss14BackgroundDataD1Ev(QCss::BackgroundData *self) {
  delete self;
}

#endif  // !defined(QT_NO_CSSPARSER)
#endif  // QT_CONFIG(cssparser)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(cssparser)
#if !defined(QT_NO_CSSPARSER)
#include <QtCore/qstring.h>

//  QCss::BackgroundData::BackgroundData()
extern "C" Q_DECL_EXPORT
QCss::BackgroundData *ritual_ZN4QCss14BackgroundDataC1Ev() {
  return new QCss::BackgroundData();
}

//  QCss::BackgroundData::BackgroundData(const QCss::BackgroundData &other)
extern "C" Q_DECL_EXPORT
QCss::BackgroundData *ritual_ZN4QCss14BackgroundDataC1ERKS0_(
    const QCss::BackgroundData *other) {
  return new QCss::BackgroundData(*other);
}

//  reads the data member BrushData QCss::BackgroundData::brush
extern "C" Q_DECL_EXPORT
QCss::BrushData *ritual_get_4QCss14BackgroundData5brush(
    QCss::BackgroundData *self) {
  return &self->brush;
}

//  writes the data member BrushData QCss::BackgroundData::brush
extern "C" Q_DECL_EXPORT
void ritual_set_4QCss14BackgroundData5brush(
    QCss::BackgroundData *self,
    const QCss::BrushData *value) {
  self->brush = *value;
}

//  reads the data member QString QCss::BackgroundData::image
extern "C" Q_DECL_EXPORT
QString *ritual_get_4QCss14BackgroundData5image(QCss::BackgroundData *self) {
  return new QString(self->image);
}

//  writes the data member QString QCss::BackgroundData::image
extern "C" Q_DECL_EXPORT
void ritual_set_4QCss14BackgroundData5image(
    QCss::BackgroundData *self,
    const QString *value) {
  self->image = *value;
}

//  reads the data member Repeat QCss::BackgroundData::repeat
extern "C" Q_DECL_EXPORT
QCss::Repeat ritual_get_4QCss14BackgroundData6repeat(
    QCss::BackgroundData *self) {
  return self->repeat;
}

//  writes the data member Repeat QCss::BackgroundData::repeat
extern "C" Q_DECL_EXPORT
void ritual_set_4QCss14BackgroundData6repeat(
    QCss::BackgroundData *self,
    QCss::Repeat value) {
  self->repeat = value;
}

//  reads the data member Qt::Alignment QCss::BackgroundData::alignment
extern "C" Q_DECL_EXPORT
int ritual_get_4QCss14BackgroundData9alignment(QCss::BackgroundData *self) {
  return static_cast<int>(self->alignment.toInt());
}

//  writes the data member Qt::Alignment QCss::BackgroundData::alignment
extern "C" Q_DECL_EXPORT
void ritual_set_4QCss14BackgroundData9alignment(
    QCss::BackgroundData *self,
    int value) {
  self->alignment = QFlags<Qt::AlignmentFlag>::fromInt(value);
}

#endif  // !defined(QT_NO_CSSPARSER)
#endif  // QT_CONFIG(cssparser)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(cssparser)
#if !defined(QT_NO_CSSPARSER)

//  the QMetaType of QCss::BackgroundData, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QCss_BackgroundData() {
  return new QMetaType(QMetaType::fromType<QCss::BackgroundData>());
}

#endif  // !defined(QT_NO_CSSPARSER)
#endif  // QT_CONFIG(cssparser)
