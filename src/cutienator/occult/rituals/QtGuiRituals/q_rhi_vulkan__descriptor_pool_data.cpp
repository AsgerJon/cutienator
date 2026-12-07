//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/private/qrhivulkan_p.h, Qt 6.12.0.
//  Edited by hand on 2026-11-25: the whole file stands under
//  '__has_include(<vulkan/vulkan.h>)' as well, as Qt's
//  'qvulkaninstance.h' checks it: 'qrhivulkan_p.h' needs the headers
//  of Vulkan, outside Qt, which a machine may lack.
//  Kept as it is when the generator runs again.
#include <QtGui/qtguiglobal.h>
#include <QtGui/private/qtguiglobal_p.h>
#if QT_CONFIG(vulkan) && __has_include(<vulkan/vulkan.h>)
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/private/qrhivulkan_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QRhiVulkan::DescriptorPoolData::DescriptorPoolData()
extern "C" Q_DECL_EXPORT
QRhiVulkan::DescriptorPoolData *ritual_ZN10QRhiVulkan18DescriptorPoolDataC1Ev() {
  return new QRhiVulkan::DescriptorPoolData();
}

//  QRhiVulkan::DescriptorPoolData::~DescriptorPoolData()
extern "C" Q_DECL_EXPORT
void ritual_ZN10QRhiVulkan18DescriptorPoolDataD1Ev(
    QRhiVulkan::DescriptorPoolData *self) {
  delete self;
}

#endif  // QT_CONFIG(vulkan) && __has_include(<vulkan/vulkan.h>)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(vulkan) && __has_include(<vulkan/vulkan.h>)

//  QRhiVulkan::DescriptorPoolData::DescriptorPoolData(const
//      QRhiVulkan::DescriptorPoolData &other)
extern "C" Q_DECL_EXPORT
QRhiVulkan::DescriptorPoolData *ritual_ZN10QRhiVulkan18DescriptorPoolDataC1ERKS0_(
    const QRhiVulkan::DescriptorPoolData *other) {
  return new QRhiVulkan::DescriptorPoolData(*other);
}

//  reads the data member VkDescriptorPool
//      QRhiVulkan::DescriptorPoolData::pool
extern "C" Q_DECL_EXPORT
VkDescriptorPool ritual_get_10QRhiVulkan18DescriptorPoolData4pool(
    QRhiVulkan::DescriptorPoolData *self) {
  return self->pool;
}

//  writes the data member VkDescriptorPool
//      QRhiVulkan::DescriptorPoolData::pool
extern "C" Q_DECL_EXPORT
void ritual_set_10QRhiVulkan18DescriptorPoolData4pool(
    QRhiVulkan::DescriptorPoolData *self,
    VkDescriptorPool value) {
  self->pool = value;
}

//  reads the data member int QRhiVulkan::DescriptorPoolData::refCount
extern "C" Q_DECL_EXPORT
int ritual_get_10QRhiVulkan18DescriptorPoolData8refCount(
    QRhiVulkan::DescriptorPoolData *self) {
  return self->refCount;
}

//  writes the data member int QRhiVulkan::DescriptorPoolData::refCount
extern "C" Q_DECL_EXPORT
void ritual_set_10QRhiVulkan18DescriptorPoolData8refCount(
    QRhiVulkan::DescriptorPoolData *self,
    int value) {
  self->refCount = value;
}

//  reads the data member int QRhiVulkan::DescriptorPoolData::allocedDescSets
extern "C" Q_DECL_EXPORT
int ritual_get_10QRhiVulkan18DescriptorPoolData15allocedDescSets(
    QRhiVulkan::DescriptorPoolData *self) {
  return self->allocedDescSets;
}

//  writes the data member int
//      QRhiVulkan::DescriptorPoolData::allocedDescSets
extern "C" Q_DECL_EXPORT
void ritual_set_10QRhiVulkan18DescriptorPoolData15allocedDescSets(
    QRhiVulkan::DescriptorPoolData *self,
    int value) {
  self->allocedDescSets = value;
}

#endif  // QT_CONFIG(vulkan) && __has_include(<vulkan/vulkan.h>)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(vulkan)

//  the QMetaType of QRhiVulkan::DescriptorPoolData, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QRhiVulkan_DescriptorPoolData() {
  return new QMetaType(QMetaType::fromType<QRhiVulkan::DescriptorPoolData>());
}

#endif  // QT_CONFIG(vulkan)
