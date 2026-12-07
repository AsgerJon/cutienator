//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/qvulkaninstance.h, Qt 6.12.0. Changes made here are lost.
#include <QtGui/qtguiglobal.h>
#if QT_CONFIG(vulkan)
#if QT_CONFIG(vulkan) || defined(Q_QDOC)
#if __has_include(<vulkan/vulkan.h>) || defined(Q_QDOC)
#include <QtGui/QtGui>
#include <QtGui/qvulkaninstance.h>

//  QVulkanLayer::~QVulkanLayer()
extern "C" Q_DECL_EXPORT
void ritual_ZN12QVulkanLayerD1Ev(QVulkanLayer *self) {
  delete self;
}

#endif  // __has_include(<vulkan/vulkan.h>) || defined(Q_QDOC)
#endif  // QT_CONFIG(vulkan) || defined(Q_QDOC)
#endif  // QT_CONFIG(vulkan)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(vulkan)
#if QT_CONFIG(vulkan) || defined(Q_QDOC)
#if __has_include(<vulkan/vulkan.h>) || defined(Q_QDOC)
#include <QtCore/qbytearray.h>
#include <QtCore/qversionnumber.h>

//  QVulkanLayer::QVulkanLayer()
extern "C" Q_DECL_EXPORT
QVulkanLayer *ritual_ZN12QVulkanLayerC1Ev() {
  return new QVulkanLayer();
}

//  QVulkanLayer::QVulkanLayer(const QVulkanLayer &other)
extern "C" Q_DECL_EXPORT
QVulkanLayer *ritual_ZN12QVulkanLayerC1ERKS_(const QVulkanLayer *other) {
  return new QVulkanLayer(*other);
}

//  reads the data member QByteArray QVulkanLayer::name
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_12QVulkanLayer4name(QVulkanLayer *self) {
  return &self->name;
}

//  writes the data member QByteArray QVulkanLayer::name
extern "C" Q_DECL_EXPORT
void ritual_set_12QVulkanLayer4name(
    QVulkanLayer *self,
    const QByteArray *value) {
  self->name = *value;
}

//  reads the data member uint32_t QVulkanLayer::version
extern "C" Q_DECL_EXPORT
uint32_t ritual_get_12QVulkanLayer7version(QVulkanLayer *self) {
  return self->version;
}

//  writes the data member uint32_t QVulkanLayer::version
extern "C" Q_DECL_EXPORT
void ritual_set_12QVulkanLayer7version(QVulkanLayer *self, uint32_t value) {
  self->version = value;
}

//  reads the data member QVersionNumber QVulkanLayer::specVersion
extern "C" Q_DECL_EXPORT
QVersionNumber *ritual_get_12QVulkanLayer11specVersion(QVulkanLayer *self) {
  return &self->specVersion;
}

//  writes the data member QVersionNumber QVulkanLayer::specVersion
extern "C" Q_DECL_EXPORT
void ritual_set_12QVulkanLayer11specVersion(
    QVulkanLayer *self,
    const QVersionNumber *value) {
  self->specVersion = *value;
}

//  reads the data member QByteArray QVulkanLayer::description
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_12QVulkanLayer11description(QVulkanLayer *self) {
  return &self->description;
}

//  writes the data member QByteArray QVulkanLayer::description
extern "C" Q_DECL_EXPORT
void ritual_set_12QVulkanLayer11description(
    QVulkanLayer *self,
    const QByteArray *value) {
  self->description = *value;
}

#endif  // __has_include(<vulkan/vulkan.h>) || defined(Q_QDOC)
#endif  // QT_CONFIG(vulkan) || defined(Q_QDOC)
#endif  // QT_CONFIG(vulkan)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(vulkan)
#if QT_CONFIG(vulkan) || defined(Q_QDOC)
#if __has_include(<vulkan/vulkan.h>) || defined(Q_QDOC)

//  the QMetaType of QVulkanLayer, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QVulkanLayer() {
  return new QMetaType(QMetaType::fromType<QVulkanLayer>());
}

#endif  // __has_include(<vulkan/vulkan.h>) || defined(Q_QDOC)
#endif  // QT_CONFIG(vulkan) || defined(Q_QDOC)
#endif  // QT_CONFIG(vulkan)
