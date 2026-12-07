//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick3DUtils/6.12.0/QtQuick3DUtils/private/qqsbcollection_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtQuick3DUtils/private/qtquick3dutilsglobal_p.h>
#include <QtQuick3DUtils/QtQuick3DUtils>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DUtils/private/qqsbcollection_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qbytearray.h>

//  QByteArray QQsbCollection::EntryDesc::generateSha() const
extern "C" Q_DECL_EXPORT
QByteArray *ritual_ZNK14QQsbCollection9EntryDesc11generateShaEv(
    const QQsbCollection::EntryDesc *self) {
  return new QByteArray(self->generateSha());
}

//  QByteArray QQsbCollection::EntryDesc::generateSha(const QByteArray
//      &materialKey, const FeatureSet &featureSet)
extern "C" Q_DECL_EXPORT
QByteArray *ritual_ZN14QQsbCollection9EntryDesc11generateShaERK10QByteArrayRK4QMapIS1_bE(
    const QByteArray *materialKey,
    const QQsbCollection::FeatureSet *featureSet) {
  return new QByteArray(
      QQsbCollection::EntryDesc::generateSha(
          *materialKey,
          *featureSet));
}

//  QQsbCollection::EntryDesc::~EntryDesc()
extern "C" Q_DECL_EXPORT
void ritual_ZN14QQsbCollection9EntryDescD1Ev(
    QQsbCollection::EntryDesc *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtGui/QtGui>
#include <QtGui/rhi/qshader.h>

//  QQsbCollection::EntryDesc::EntryDesc()
extern "C" Q_DECL_EXPORT
QQsbCollection::EntryDesc *ritual_ZN14QQsbCollection9EntryDescC1Ev() {
  return new QQsbCollection::EntryDesc();
}

//  QQsbCollection::EntryDesc::EntryDesc(const QQsbCollection::EntryDesc
//      &other)
extern "C" Q_DECL_EXPORT
QQsbCollection::EntryDesc *ritual_ZN14QQsbCollection9EntryDescC1ERKS0_(
    const QQsbCollection::EntryDesc *other) {
  return new QQsbCollection::EntryDesc(*other);
}

//  reads the data member QByteArray QQsbCollection::EntryDesc::materialKey
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_14QQsbCollection9EntryDesc11materialKey(
    QQsbCollection::EntryDesc *self) {
  return &self->materialKey;
}

//  writes the data member QByteArray QQsbCollection::EntryDesc::materialKey
extern "C" Q_DECL_EXPORT
void ritual_set_14QQsbCollection9EntryDesc11materialKey(
    QQsbCollection::EntryDesc *self,
    const QByteArray *value) {
  self->materialKey = *value;
}

//  reads the data member QShader QQsbCollection::EntryDesc::vertShader
extern "C" Q_DECL_EXPORT
QShader *ritual_get_14QQsbCollection9EntryDesc10vertShader(
    QQsbCollection::EntryDesc *self) {
  return &self->vertShader;
}

//  writes the data member QShader QQsbCollection::EntryDesc::vertShader
extern "C" Q_DECL_EXPORT
void ritual_set_14QQsbCollection9EntryDesc10vertShader(
    QQsbCollection::EntryDesc *self,
    const QShader *value) {
  self->vertShader = *value;
}

//  reads the data member QShader QQsbCollection::EntryDesc::fragShader
extern "C" Q_DECL_EXPORT
QShader *ritual_get_14QQsbCollection9EntryDesc10fragShader(
    QQsbCollection::EntryDesc *self) {
  return &self->fragShader;
}

//  writes the data member QShader QQsbCollection::EntryDesc::fragShader
extern "C" Q_DECL_EXPORT
void ritual_set_14QQsbCollection9EntryDesc10fragShader(
    QQsbCollection::EntryDesc *self,
    const QShader *value) {
  self->fragShader = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmap.h>
#include <QtCore/qhash.h>
#include <iterator>

//  reads the data member FeatureSet QQsbCollection::EntryDesc::featureSet
extern "C" Q_DECL_EXPORT
QMap<QByteArray, bool> *ritual_get_14QQsbCollection9EntryDesc10featureSet(
    QQsbCollection::EntryDesc *self) {
  return &self->featureSet;
}

//  writes the data member FeatureSet QQsbCollection::EntryDesc::featureSet
extern "C" Q_DECL_EXPORT
void ritual_set_14QQsbCollection9EntryDesc10featureSet(
    QQsbCollection::EntryDesc *self,
    const QMap<QByteArray, bool> *value) {
  self->featureSet = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQsbCollection::EntryDesc, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQsbCollection_EntryDesc() {
  return new QMetaType(QMetaType::fromType<QQsbCollection::EntryDesc>());
}
