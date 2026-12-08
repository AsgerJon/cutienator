//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/private/qimagescale_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/private/qimagescale_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QImageScale::QImageScaleInfo::~QImageScaleInfo()
extern "C" Q_DECL_EXPORT
void ritual_ZN11QImageScale15QImageScaleInfoD1Ev(
    QImageScale::QImageScaleInfo *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QImageScale::QImageScaleInfo::QImageScaleInfo()
extern "C" Q_DECL_EXPORT
QImageScale::QImageScaleInfo *ritual_ZN11QImageScale15QImageScaleInfoC1Ev() {
  return new QImageScale::QImageScaleInfo();
}

//  QImageScale::QImageScaleInfo::QImageScaleInfo(const
//      QImageScale::QImageScaleInfo &other)
extern "C" Q_DECL_EXPORT
QImageScale::QImageScaleInfo *ritual_ZN11QImageScale15QImageScaleInfoC1ERKS0_(
    const QImageScale::QImageScaleInfo *other) {
  return new QImageScale::QImageScaleInfo(*other);
}

//  reads the data member const unsigned int **
//      QImageScale::QImageScaleInfo::ypoints
extern "C" Q_DECL_EXPORT
const unsigned int **ritual_get_11QImageScale15QImageScaleInfo7ypoints(
    QImageScale::QImageScaleInfo *self) {
  return self->ypoints;
}

//  writes the data member const unsigned int **
//      QImageScale::QImageScaleInfo::ypoints
extern "C" Q_DECL_EXPORT
void ritual_set_11QImageScale15QImageScaleInfo7ypoints(
    QImageScale::QImageScaleInfo *self,
    const unsigned int **value) {
  self->ypoints = value;
}

//  reads the data member int QImageScale::QImageScaleInfo::xup_yup
extern "C" Q_DECL_EXPORT
int ritual_get_11QImageScale15QImageScaleInfo7xup_yup(
    QImageScale::QImageScaleInfo *self) {
  return self->xup_yup;
}

//  writes the data member int QImageScale::QImageScaleInfo::xup_yup
extern "C" Q_DECL_EXPORT
void ritual_set_11QImageScale15QImageScaleInfo7xup_yup(
    QImageScale::QImageScaleInfo *self,
    int value) {
  self->xup_yup = value;
}

//  reads the data member int QImageScale::QImageScaleInfo::sh
extern "C" Q_DECL_EXPORT
int ritual_get_11QImageScale15QImageScaleInfo2sh(
    QImageScale::QImageScaleInfo *self) {
  return self->sh;
}

//  writes the data member int QImageScale::QImageScaleInfo::sh
extern "C" Q_DECL_EXPORT
void ritual_set_11QImageScale15QImageScaleInfo2sh(
    QImageScale::QImageScaleInfo *self,
    int value) {
  self->sh = value;
}

//  reads the data member int QImageScale::QImageScaleInfo::sw
extern "C" Q_DECL_EXPORT
int ritual_get_11QImageScale15QImageScaleInfo2sw(
    QImageScale::QImageScaleInfo *self) {
  return self->sw;
}

//  writes the data member int QImageScale::QImageScaleInfo::sw
extern "C" Q_DECL_EXPORT
void ritual_set_11QImageScale15QImageScaleInfo2sw(
    QImageScale::QImageScaleInfo *self,
    int value) {
  self->sw = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QImageScale::QImageScaleInfo, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QImageScale_QImageScaleInfo() {
  return new QMetaType(QMetaType::fromType<QImageScale::QImageScaleInfo>());
}
