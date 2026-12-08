//  Written by dev_tooling.RitualGenerator from the records of
//  QtOpcUa/6.12.0/QtOpcUa/private/qopcuanodecreationattributes_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtOpcUa/QtOpcUa>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtOpcUa/private/qopcuanodecreationattributes_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QOpcUaNodeCreationAttributesPrivate::QOpcUaNodeCreationAttributesPrivate(
//      )
extern "C" Q_DECL_EXPORT
QOpcUaNodeCreationAttributesPrivate *ritual_ZN35QOpcUaNodeCreationAttributesPrivateC1Ev() {
  return new QOpcUaNodeCreationAttributesPrivate();
}

//  void QOpcUaNodeCreationAttributesPrivate::setAttributeInMask(QOpcUaNodeCr
//      eationAttributesPrivate::BitMask attribute)
extern "C" Q_DECL_EXPORT
void ritual_ZN35QOpcUaNodeCreationAttributesPrivate18setAttributeInMaskENS_7BitMaskE(
    QOpcUaNodeCreationAttributesPrivate *self,
    QOpcUaNodeCreationAttributesPrivate::BitMask attribute) {
  self->setAttributeInMask(attribute);
}

//  bool QOpcUaNodeCreationAttributesPrivate::attributeSet(QOpcUaNodeCreation
//      AttributesPrivate::BitMask attribute) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK35QOpcUaNodeCreationAttributesPrivate12attributeSetENS_7BitMaskE(
    const QOpcUaNodeCreationAttributesPrivate *self,
    QOpcUaNodeCreationAttributesPrivate::BitMask attribute) {
  return self->attributeSet(attribute);
}

//  QOpcUaNodeCreationAttributesPrivate::~QOpcUaNodeCreationAttributesPrivate
//      ()
extern "C" Q_DECL_EXPORT
void ritual_ZN35QOpcUaNodeCreationAttributesPrivateD1Ev(
    QOpcUaNodeCreationAttributesPrivate *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qstring.h>
#include <QtOpcUa/qopcualocalizedtext.h>
#include <QtCore/qvariant.h>
#include <QtCore/qlist.h>

//  QOpcUaNodeCreationAttributesPrivate::QOpcUaNodeCreationAttributesPrivate(
//      const QOpcUaNodeCreationAttributesPrivate &other)
extern "C" Q_DECL_EXPORT
QOpcUaNodeCreationAttributesPrivate *ritual_ZN35QOpcUaNodeCreationAttributesPrivateC1ERKS_(
    const QOpcUaNodeCreationAttributesPrivate *other) {
  return new QOpcUaNodeCreationAttributesPrivate(*other);
}

//  reads the data member quint32 QOpcUaNodeCreationAttributesPrivate::mask
extern "C" Q_DECL_EXPORT
quint32 ritual_get_35QOpcUaNodeCreationAttributesPrivate4mask(
    QOpcUaNodeCreationAttributesPrivate *self) {
  return self->mask;
}

//  writes the data member quint32 QOpcUaNodeCreationAttributesPrivate::mask
extern "C" Q_DECL_EXPORT
void ritual_set_35QOpcUaNodeCreationAttributesPrivate4mask(
    QOpcUaNodeCreationAttributesPrivate *self,
    quint32 value) {
  self->mask = value;
}

//  reads the data member QOpcUa::AccessLevel
//      QOpcUaNodeCreationAttributesPrivate::accessLevel
extern "C" Q_DECL_EXPORT
int ritual_get_35QOpcUaNodeCreationAttributesPrivate11accessLevel(
    QOpcUaNodeCreationAttributesPrivate *self) {
  return static_cast<int>(self->accessLevel.toInt());
}

//  writes the data member QOpcUa::AccessLevel
//      QOpcUaNodeCreationAttributesPrivate::accessLevel
extern "C" Q_DECL_EXPORT
void ritual_set_35QOpcUaNodeCreationAttributesPrivate11accessLevel(
    QOpcUaNodeCreationAttributesPrivate *self,
    int value) {
  self->accessLevel = QFlags<QOpcUa::AccessLevelBit>::fromInt(value);
}

//  reads the data member QList<quint32>
//      QOpcUaNodeCreationAttributesPrivate::arrayDimensions
extern "C" Q_DECL_EXPORT
QList<unsigned int> *ritual_get_35QOpcUaNodeCreationAttributesPrivate15arrayDimensions(
    QOpcUaNodeCreationAttributesPrivate *self) {
  return &self->arrayDimensions;
}

//  writes the data member QList<quint32>
//      QOpcUaNodeCreationAttributesPrivate::arrayDimensions
extern "C" Q_DECL_EXPORT
void ritual_set_35QOpcUaNodeCreationAttributesPrivate15arrayDimensions(
    QOpcUaNodeCreationAttributesPrivate *self,
    const QList<unsigned int> *value) {
  self->arrayDimensions = *value;
}

//  reads the data member bool
//      QOpcUaNodeCreationAttributesPrivate::containsNoLoops
extern "C" Q_DECL_EXPORT
bool ritual_get_35QOpcUaNodeCreationAttributesPrivate15containsNoLoops(
    QOpcUaNodeCreationAttributesPrivate *self) {
  return self->containsNoLoops;
}

//  writes the data member bool
//      QOpcUaNodeCreationAttributesPrivate::containsNoLoops
extern "C" Q_DECL_EXPORT
void ritual_set_35QOpcUaNodeCreationAttributesPrivate15containsNoLoops(
    QOpcUaNodeCreationAttributesPrivate *self,
    bool value) {
  self->containsNoLoops = value;
}

//  reads the data member QString
//      QOpcUaNodeCreationAttributesPrivate::dataTypeId
extern "C" Q_DECL_EXPORT
QString *ritual_get_35QOpcUaNodeCreationAttributesPrivate10dataTypeId(
    QOpcUaNodeCreationAttributesPrivate *self) {
  return new QString(self->dataTypeId);
}

//  writes the data member QString
//      QOpcUaNodeCreationAttributesPrivate::dataTypeId
extern "C" Q_DECL_EXPORT
void ritual_set_35QOpcUaNodeCreationAttributesPrivate10dataTypeId(
    QOpcUaNodeCreationAttributesPrivate *self,
    const QString *value) {
  self->dataTypeId = *value;
}

//  reads the data member QOpcUaLocalizedText
//      QOpcUaNodeCreationAttributesPrivate::description
extern "C" Q_DECL_EXPORT
QOpcUaLocalizedText *ritual_get_35QOpcUaNodeCreationAttributesPrivate11description(
    QOpcUaNodeCreationAttributesPrivate *self) {
  return &self->description;
}

//  writes the data member QOpcUaLocalizedText
//      QOpcUaNodeCreationAttributesPrivate::description
extern "C" Q_DECL_EXPORT
void ritual_set_35QOpcUaNodeCreationAttributesPrivate11description(
    QOpcUaNodeCreationAttributesPrivate *self,
    const QOpcUaLocalizedText *value) {
  self->description = *value;
}

//  reads the data member QOpcUaLocalizedText
//      QOpcUaNodeCreationAttributesPrivate::displayName
extern "C" Q_DECL_EXPORT
QOpcUaLocalizedText *ritual_get_35QOpcUaNodeCreationAttributesPrivate11displayName(
    QOpcUaNodeCreationAttributesPrivate *self) {
  return &self->displayName;
}

//  writes the data member QOpcUaLocalizedText
//      QOpcUaNodeCreationAttributesPrivate::displayName
extern "C" Q_DECL_EXPORT
void ritual_set_35QOpcUaNodeCreationAttributesPrivate11displayName(
    QOpcUaNodeCreationAttributesPrivate *self,
    const QOpcUaLocalizedText *value) {
  self->displayName = *value;
}

//  reads the data member QOpcUa::EventNotifier
//      QOpcUaNodeCreationAttributesPrivate::eventNotifier
extern "C" Q_DECL_EXPORT
int ritual_get_35QOpcUaNodeCreationAttributesPrivate13eventNotifier(
    QOpcUaNodeCreationAttributesPrivate *self) {
  return static_cast<int>(self->eventNotifier.toInt());
}

//  writes the data member QOpcUa::EventNotifier
//      QOpcUaNodeCreationAttributesPrivate::eventNotifier
extern "C" Q_DECL_EXPORT
void ritual_set_35QOpcUaNodeCreationAttributesPrivate13eventNotifier(
    QOpcUaNodeCreationAttributesPrivate *self,
    int value) {
  self->eventNotifier = QFlags<QOpcUa::EventNotifierBit>::fromInt(value);
}

//  reads the data member bool
//      QOpcUaNodeCreationAttributesPrivate::executable
extern "C" Q_DECL_EXPORT
bool ritual_get_35QOpcUaNodeCreationAttributesPrivate10executable(
    QOpcUaNodeCreationAttributesPrivate *self) {
  return self->executable;
}

//  writes the data member bool
//      QOpcUaNodeCreationAttributesPrivate::executable
extern "C" Q_DECL_EXPORT
void ritual_set_35QOpcUaNodeCreationAttributesPrivate10executable(
    QOpcUaNodeCreationAttributesPrivate *self,
    bool value) {
  self->executable = value;
}

//  reads the data member bool
//      QOpcUaNodeCreationAttributesPrivate::historizing
extern "C" Q_DECL_EXPORT
bool ritual_get_35QOpcUaNodeCreationAttributesPrivate11historizing(
    QOpcUaNodeCreationAttributesPrivate *self) {
  return self->historizing;
}

//  writes the data member bool
//      QOpcUaNodeCreationAttributesPrivate::historizing
extern "C" Q_DECL_EXPORT
void ritual_set_35QOpcUaNodeCreationAttributesPrivate11historizing(
    QOpcUaNodeCreationAttributesPrivate *self,
    bool value) {
  self->historizing = value;
}

//  reads the data member QOpcUaLocalizedText
//      QOpcUaNodeCreationAttributesPrivate::inverseName
extern "C" Q_DECL_EXPORT
QOpcUaLocalizedText *ritual_get_35QOpcUaNodeCreationAttributesPrivate11inverseName(
    QOpcUaNodeCreationAttributesPrivate *self) {
  return &self->inverseName;
}

//  writes the data member QOpcUaLocalizedText
//      QOpcUaNodeCreationAttributesPrivate::inverseName
extern "C" Q_DECL_EXPORT
void ritual_set_35QOpcUaNodeCreationAttributesPrivate11inverseName(
    QOpcUaNodeCreationAttributesPrivate *self,
    const QOpcUaLocalizedText *value) {
  self->inverseName = *value;
}

//  reads the data member bool
//      QOpcUaNodeCreationAttributesPrivate::isAbstract
extern "C" Q_DECL_EXPORT
bool ritual_get_35QOpcUaNodeCreationAttributesPrivate10isAbstract(
    QOpcUaNodeCreationAttributesPrivate *self) {
  return self->isAbstract;
}

//  writes the data member bool
//      QOpcUaNodeCreationAttributesPrivate::isAbstract
extern "C" Q_DECL_EXPORT
void ritual_set_35QOpcUaNodeCreationAttributesPrivate10isAbstract(
    QOpcUaNodeCreationAttributesPrivate *self,
    bool value) {
  self->isAbstract = value;
}

//  reads the data member double
//      QOpcUaNodeCreationAttributesPrivate::minimumSamplingInterval
extern "C" Q_DECL_EXPORT
double ritual_get_35QOpcUaNodeCreationAttributesPrivate23minimumSamplingInterval(
    QOpcUaNodeCreationAttributesPrivate *self) {
  return self->minimumSamplingInterval;
}

//  writes the data member double
//      QOpcUaNodeCreationAttributesPrivate::minimumSamplingInterval
extern "C" Q_DECL_EXPORT
void ritual_set_35QOpcUaNodeCreationAttributesPrivate23minimumSamplingInterval(
    QOpcUaNodeCreationAttributesPrivate *self,
    double value) {
  self->minimumSamplingInterval = value;
}

//  reads the data member bool QOpcUaNodeCreationAttributesPrivate::symmetric
extern "C" Q_DECL_EXPORT
bool ritual_get_35QOpcUaNodeCreationAttributesPrivate9symmetric(
    QOpcUaNodeCreationAttributesPrivate *self) {
  return self->symmetric;
}

//  writes the data member bool
//      QOpcUaNodeCreationAttributesPrivate::symmetric
extern "C" Q_DECL_EXPORT
void ritual_set_35QOpcUaNodeCreationAttributesPrivate9symmetric(
    QOpcUaNodeCreationAttributesPrivate *self,
    bool value) {
  self->symmetric = value;
}

//  reads the data member QOpcUa::AccessLevel
//      QOpcUaNodeCreationAttributesPrivate::userAccessLevel
extern "C" Q_DECL_EXPORT
int ritual_get_35QOpcUaNodeCreationAttributesPrivate15userAccessLevel(
    QOpcUaNodeCreationAttributesPrivate *self) {
  return static_cast<int>(self->userAccessLevel.toInt());
}

//  writes the data member QOpcUa::AccessLevel
//      QOpcUaNodeCreationAttributesPrivate::userAccessLevel
extern "C" Q_DECL_EXPORT
void ritual_set_35QOpcUaNodeCreationAttributesPrivate15userAccessLevel(
    QOpcUaNodeCreationAttributesPrivate *self,
    int value) {
  self->userAccessLevel = QFlags<QOpcUa::AccessLevelBit>::fromInt(value);
}

//  reads the data member bool
//      QOpcUaNodeCreationAttributesPrivate::userExecutable
extern "C" Q_DECL_EXPORT
bool ritual_get_35QOpcUaNodeCreationAttributesPrivate14userExecutable(
    QOpcUaNodeCreationAttributesPrivate *self) {
  return self->userExecutable;
}

//  writes the data member bool
//      QOpcUaNodeCreationAttributesPrivate::userExecutable
extern "C" Q_DECL_EXPORT
void ritual_set_35QOpcUaNodeCreationAttributesPrivate14userExecutable(
    QOpcUaNodeCreationAttributesPrivate *self,
    bool value) {
  self->userExecutable = value;
}

//  reads the data member QOpcUa::WriteMask
//      QOpcUaNodeCreationAttributesPrivate::userWriteMask
extern "C" Q_DECL_EXPORT
int ritual_get_35QOpcUaNodeCreationAttributesPrivate13userWriteMask(
    QOpcUaNodeCreationAttributesPrivate *self) {
  return static_cast<int>(self->userWriteMask.toInt());
}

//  writes the data member QOpcUa::WriteMask
//      QOpcUaNodeCreationAttributesPrivate::userWriteMask
extern "C" Q_DECL_EXPORT
void ritual_set_35QOpcUaNodeCreationAttributesPrivate13userWriteMask(
    QOpcUaNodeCreationAttributesPrivate *self,
    int value) {
  self->userWriteMask = QFlags<QOpcUa::WriteMaskBit>::fromInt(value);
}

//  reads the data member qint32
//      QOpcUaNodeCreationAttributesPrivate::valueRank
extern "C" Q_DECL_EXPORT
qint32 ritual_get_35QOpcUaNodeCreationAttributesPrivate9valueRank(
    QOpcUaNodeCreationAttributesPrivate *self) {
  return self->valueRank;
}

//  writes the data member qint32
//      QOpcUaNodeCreationAttributesPrivate::valueRank
extern "C" Q_DECL_EXPORT
void ritual_set_35QOpcUaNodeCreationAttributesPrivate9valueRank(
    QOpcUaNodeCreationAttributesPrivate *self,
    qint32 value) {
  self->valueRank = value;
}

//  reads the data member QOpcUa::WriteMask
//      QOpcUaNodeCreationAttributesPrivate::writeMask
extern "C" Q_DECL_EXPORT
int ritual_get_35QOpcUaNodeCreationAttributesPrivate9writeMask(
    QOpcUaNodeCreationAttributesPrivate *self) {
  return static_cast<int>(self->writeMask.toInt());
}

//  writes the data member QOpcUa::WriteMask
//      QOpcUaNodeCreationAttributesPrivate::writeMask
extern "C" Q_DECL_EXPORT
void ritual_set_35QOpcUaNodeCreationAttributesPrivate9writeMask(
    QOpcUaNodeCreationAttributesPrivate *self,
    int value) {
  self->writeMask = QFlags<QOpcUa::WriteMaskBit>::fromInt(value);
}

//  reads the data member QVariant QOpcUaNodeCreationAttributesPrivate::value
extern "C" Q_DECL_EXPORT
QVariant *ritual_get_35QOpcUaNodeCreationAttributesPrivate5value(
    QOpcUaNodeCreationAttributesPrivate *self) {
  return &self->value;
}

//  writes the data member QVariant
//      QOpcUaNodeCreationAttributesPrivate::value
extern "C" Q_DECL_EXPORT
void ritual_set_35QOpcUaNodeCreationAttributesPrivate5value(
    QOpcUaNodeCreationAttributesPrivate *self,
    const QVariant *value) {
  self->value = *value;
}

//  reads the data member QOpcUa::Types
//      QOpcUaNodeCreationAttributesPrivate::valueType
extern "C" Q_DECL_EXPORT
QOpcUa::Types ritual_get_35QOpcUaNodeCreationAttributesPrivate9valueType(
    QOpcUaNodeCreationAttributesPrivate *self) {
  return self->valueType;
}

//  writes the data member QOpcUa::Types
//      QOpcUaNodeCreationAttributesPrivate::valueType
extern "C" Q_DECL_EXPORT
void ritual_set_35QOpcUaNodeCreationAttributesPrivate9valueType(
    QOpcUaNodeCreationAttributesPrivate *self,
    QOpcUa::Types value) {
  self->valueType = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QOpcUaNodeCreationAttributesPrivate, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QOpcUaNodeCreationAttributesPrivate() {
  return new QMetaType(QMetaType::fromType<QOpcUaNodeCreationAttributesPrivate>());
}
