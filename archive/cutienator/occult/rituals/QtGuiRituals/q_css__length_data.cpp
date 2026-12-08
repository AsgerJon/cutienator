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

//  QCss::LengthData::~LengthData()
extern "C" Q_DECL_EXPORT
void ritual_ZN4QCss10LengthDataD1Ev(QCss::LengthData *self) {
  delete self;
}

#endif  // !defined(QT_NO_CSSPARSER)
#endif  // QT_CONFIG(cssparser)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(cssparser)
#if !defined(QT_NO_CSSPARSER)

//  QCss::LengthData::LengthData()
extern "C" Q_DECL_EXPORT
QCss::LengthData *ritual_ZN4QCss10LengthDataC1Ev() {
  return new QCss::LengthData();
}

//  QCss::LengthData::LengthData(const QCss::LengthData &other)
extern "C" Q_DECL_EXPORT
QCss::LengthData *ritual_ZN4QCss10LengthDataC1ERKS0_(
    const QCss::LengthData *other) {
  return new QCss::LengthData(*other);
}

//  reads the data member qreal QCss::LengthData::number
extern "C" Q_DECL_EXPORT
qreal ritual_get_4QCss10LengthData6number(QCss::LengthData *self) {
  return self->number;
}

//  writes the data member qreal QCss::LengthData::number
extern "C" Q_DECL_EXPORT
void ritual_set_4QCss10LengthData6number(
    QCss::LengthData *self,
    qreal value) {
  self->number = value;
}

#endif  // !defined(QT_NO_CSSPARSER)
#endif  // QT_CONFIG(cssparser)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(cssparser)
#if !defined(QT_NO_CSSPARSER)

//  the QMetaType of QCss::LengthData, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QCss_LengthData() {
  return new QMetaType(QMetaType::fromType<QCss::LengthData>());
}

#endif  // !defined(QT_NO_CSSPARSER)
#endif  // QT_CONFIG(cssparser)
