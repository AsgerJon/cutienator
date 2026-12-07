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

//  QCss::BorderData::~BorderData()
extern "C" Q_DECL_EXPORT
void ritual_ZN4QCss10BorderDataD1Ev(QCss::BorderData *self) {
  delete self;
}

#endif  // !defined(QT_NO_CSSPARSER)
#endif  // QT_CONFIG(cssparser)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(cssparser)
#if !defined(QT_NO_CSSPARSER)

//  QCss::BorderData::BorderData()
extern "C" Q_DECL_EXPORT
QCss::BorderData *ritual_ZN4QCss10BorderDataC1Ev() {
  return new QCss::BorderData();
}

//  QCss::BorderData::BorderData(const QCss::BorderData &other)
extern "C" Q_DECL_EXPORT
QCss::BorderData *ritual_ZN4QCss10BorderDataC1ERKS0_(
    const QCss::BorderData *other) {
  return new QCss::BorderData(*other);
}

//  reads the data member LengthData QCss::BorderData::width
extern "C" Q_DECL_EXPORT
QCss::LengthData *ritual_get_4QCss10BorderData5width(
    QCss::BorderData *self) {
  return &self->width;
}

//  writes the data member LengthData QCss::BorderData::width
extern "C" Q_DECL_EXPORT
void ritual_set_4QCss10BorderData5width(
    QCss::BorderData *self,
    const QCss::LengthData *value) {
  self->width = *value;
}

//  reads the data member BorderStyle QCss::BorderData::style
extern "C" Q_DECL_EXPORT
QCss::BorderStyle ritual_get_4QCss10BorderData5style(
    QCss::BorderData *self) {
  return self->style;
}

//  writes the data member BorderStyle QCss::BorderData::style
extern "C" Q_DECL_EXPORT
void ritual_set_4QCss10BorderData5style(
    QCss::BorderData *self,
    QCss::BorderStyle value) {
  self->style = value;
}

//  reads the data member BrushData QCss::BorderData::color
extern "C" Q_DECL_EXPORT
QCss::BrushData *ritual_get_4QCss10BorderData5color(QCss::BorderData *self) {
  return &self->color;
}

//  writes the data member BrushData QCss::BorderData::color
extern "C" Q_DECL_EXPORT
void ritual_set_4QCss10BorderData5color(
    QCss::BorderData *self,
    const QCss::BrushData *value) {
  self->color = *value;
}

#endif  // !defined(QT_NO_CSSPARSER)
#endif  // QT_CONFIG(cssparser)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(cssparser)
#if !defined(QT_NO_CSSPARSER)

//  the QMetaType of QCss::BorderData, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QCss_BorderData() {
  return new QMetaType(QMetaType::fromType<QCss::BorderData>());
}

#endif  // !defined(QT_NO_CSSPARSER)
#endif  // QT_CONFIG(cssparser)
