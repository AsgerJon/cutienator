//  Written by dev_tooling.RitualGenerator from the records of
//  QtSvg/6.12.0/QtSvg/private/qsvghandler_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtSvg/private/qtsvgglobal_p.h>
#include <QtSvg/QtSvg>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtSvg/private/qsvghandler_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>

//  bool QSvgHandler::SvgFontData::isEmpty() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK11QSvgHandler11SvgFontData7isEmptyEv(
    const QSvgHandler::SvgFontData *self) {
  return self->isEmpty();
}

//  void QSvgHandler::SvgFontData::reset()
extern "C" Q_DECL_EXPORT
void ritual_ZN11QSvgHandler11SvgFontData5resetEv(
    QSvgHandler::SvgFontData *self) {
  self->reset();
}

//  QSvgHandler::SvgFontData::SvgFontData()
extern "C" Q_DECL_EXPORT
QSvgHandler::SvgFontData *ritual_ZN11QSvgHandler11SvgFontDataC1Ev() {
  return new QSvgHandler::SvgFontData();
}

//  reads the data member QString QSvgHandler::SvgFontData::fontFamily
extern "C" Q_DECL_EXPORT
QString *ritual_get_11QSvgHandler11SvgFontData10fontFamily(
    QSvgHandler::SvgFontData *self) {
  return new QString(self->fontFamily);
}

//  writes the data member QString QSvgHandler::SvgFontData::fontFamily
extern "C" Q_DECL_EXPORT
void ritual_set_11QSvgHandler11SvgFontData10fontFamily(
    QSvgHandler::SvgFontData *self,
    const QString *value) {
  self->fontFamily = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSvgHandler::SvgFontData, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSvgHandler_SvgFontData() {
  return new QMetaType(QMetaType::fromType<QSvgHandler::SvgFontData>());
}
