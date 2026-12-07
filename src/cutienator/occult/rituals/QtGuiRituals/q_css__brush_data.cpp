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
#include <QtGui/qbrush.h>

//  QCss::BrushData::BrushData()
extern "C" Q_DECL_EXPORT
QCss::BrushData *ritual_ZN4QCss9BrushDataC1Ev() {
  return new QCss::BrushData();
}

//  QCss::BrushData::BrushData(const QBrush &br)
extern "C" Q_DECL_EXPORT
QCss::BrushData *ritual_ZN4QCss9BrushDataC1ERK6QBrush(const QBrush *br) {
  return new QCss::BrushData(*br);
}

//  QCss::BrushData::BrushData(QPalette::ColorRole r)
extern "C" Q_DECL_EXPORT
QCss::BrushData *ritual_ZN4QCss9BrushDataC1EN8QPalette9ColorRoleE(
    QPalette::ColorRole r) {
  return new QCss::BrushData(r);
}

//  QCss::BrushData::~BrushData()
extern "C" Q_DECL_EXPORT
void ritual_ZN4QCss9BrushDataD1Ev(QCss::BrushData *self) {
  delete self;
}

#endif  // !defined(QT_NO_CSSPARSER)
#endif  // QT_CONFIG(cssparser)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(cssparser)
#if !defined(QT_NO_CSSPARSER)

//  QCss::BrushData::BrushData(const QCss::BrushData &other)
extern "C" Q_DECL_EXPORT
QCss::BrushData *ritual_ZN4QCss9BrushDataC1ERKS0_(
    const QCss::BrushData *other) {
  return new QCss::BrushData(*other);
}

//  reads the data member QBrush QCss::BrushData::brush
extern "C" Q_DECL_EXPORT
QBrush *ritual_get_4QCss9BrushData5brush(QCss::BrushData *self) {
  return &self->brush;
}

//  writes the data member QBrush QCss::BrushData::brush
extern "C" Q_DECL_EXPORT
void ritual_set_4QCss9BrushData5brush(
    QCss::BrushData *self,
    const QBrush *value) {
  self->brush = *value;
}

//  reads the data member QPalette::ColorRole QCss::BrushData::role
extern "C" Q_DECL_EXPORT
QPalette::ColorRole ritual_get_4QCss9BrushData4role(QCss::BrushData *self) {
  return self->role;
}

//  writes the data member QPalette::ColorRole QCss::BrushData::role
extern "C" Q_DECL_EXPORT
void ritual_set_4QCss9BrushData4role(
    QCss::BrushData *self,
    QPalette::ColorRole value) {
  self->role = value;
}

#endif  // !defined(QT_NO_CSSPARSER)
#endif  // QT_CONFIG(cssparser)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(cssparser)
#if !defined(QT_NO_CSSPARSER)

//  the QMetaType of QCss::BrushData, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QCss_BrushData() {
  return new QMetaType(QMetaType::fromType<QCss::BrushData>());
}

#endif  // !defined(QT_NO_CSSPARSER)
#endif  // QT_CONFIG(cssparser)
