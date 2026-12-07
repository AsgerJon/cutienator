//  Written by dev_tooling.RitualGenerator from the records of QtQuick3DRunti
//  meRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrendershadercache_p.h,
//  Qt 6.12.0. Changes made here are lost.
#include <QtQuick3DRuntimeRender/private/qtquick3druntimerenderglobal_p.h>
#include <QtQuick3DRuntimeRender/QtQuick3DRuntimeRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DRuntimeRender/private/qssgrendershadercache_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qdebug.h>

//  const char
//      *QSSGShaderFeatures::asDefineString(QSSGShaderFeatures::Feature
//      feature)
extern "C" Q_DECL_EXPORT
const char *ritual_ZN18QSSGShaderFeatures14asDefineStringENS_7FeatureE(
    QSSGShaderFeatures::Feature feature) {
  return QSSGShaderFeatures::asDefineString(feature);
}

//  Feature QSSGShaderFeatures::fromIndex(quint32 idx)
extern "C" Q_DECL_EXPORT
QSSGShaderFeatures::Feature ritual_ZN18QSSGShaderFeatures9fromIndexEj(
    quint32 idx) {
  return QSSGShaderFeatures::fromIndex(idx);
}

//  bool QSSGShaderFeatures::isNull() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK18QSSGShaderFeatures6isNullEv(
    const QSSGShaderFeatures *self) {
  return self->isNull();
}

//  bool QSSGShaderFeatures::isSet(Feature feature) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK18QSSGShaderFeatures5isSetENS_7FeatureE(
    const QSSGShaderFeatures *self,
    QSSGShaderFeatures::Feature feature) {
  return self->isSet(feature);
}

//  void QSSGShaderFeatures::set(Feature feature, bool val)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QSSGShaderFeatures3setENS_7FeatureEb(
    QSSGShaderFeatures *self,
    QSSGShaderFeatures::Feature feature,
    bool val) {
  self->set(feature, val);
}

//  bool operator==(QSSGShaderFeatures a, QSSGShaderFeatures b)
extern "C" Q_DECL_EXPORT
bool ritual_Zeq18QSSGShaderFeaturesS_(
    const QSSGShaderFeatures *a,
    const QSSGShaderFeatures *b) {
  return operator==(*a, *b);
}

//  void QSSGShaderFeatures::disableTonemapping()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QSSGShaderFeatures18disableTonemappingEv(
    QSSGShaderFeatures *self) {
  self->disableTonemapping();
}

//  QDebug operator<<(QDebug stream, const QSSGShaderFeatures &features)
extern "C" Q_DECL_EXPORT
QDebug *ritual_Zls6QDebugRK18QSSGShaderFeatures(
    const QDebug *stream,
    const QSSGShaderFeatures *features) {
  return new QDebug(operator<<(*stream, *features));
}

//  QSSGShaderFeatures::~QSSGShaderFeatures()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QSSGShaderFeaturesD1Ev(QSSGShaderFeatures *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QSSGShaderFeatures::QSSGShaderFeatures()
extern "C" Q_DECL_EXPORT
QSSGShaderFeatures *ritual_ZN18QSSGShaderFeaturesC1Ev() {
  return new QSSGShaderFeatures();
}

//  QSSGShaderFeatures::QSSGShaderFeatures(const QSSGShaderFeatures &other)
extern "C" Q_DECL_EXPORT
QSSGShaderFeatures *ritual_ZN18QSSGShaderFeaturesC1ERKS_(
    const QSSGShaderFeatures *other) {
  return new QSSGShaderFeatures(*other);
}

//  reads the data member FlagType QSSGShaderFeatures::flags
extern "C" Q_DECL_EXPORT
QSSGShaderFeatures::FlagType ritual_get_18QSSGShaderFeatures5flags(
    QSSGShaderFeatures *self) {
  return self->flags;
}

//  writes the data member FlagType QSSGShaderFeatures::flags
extern "C" Q_DECL_EXPORT
void ritual_set_18QSSGShaderFeatures5flags(
    QSSGShaderFeatures *self,
    QSSGShaderFeatures::FlagType value) {
  self->flags = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSSGShaderFeatures, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSSGShaderFeatures() {
  return new QMetaType(QMetaType::fromType<QSSGShaderFeatures>());
}
