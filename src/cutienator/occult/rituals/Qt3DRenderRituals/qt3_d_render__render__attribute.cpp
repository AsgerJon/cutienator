//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DRender/6.12.0/Qt3DRender/private/attribute_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <Qt3DRender/private/qt3drender_global_p.h>
#include <Qt3DRender/Qt3DRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DRender/private/attribute_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DCore/qnodeid.h>
#include <QtCore/qstring.h>
#include <cstring>

//  A Qt3DRender::Render::Attribute that Python can take functions over in. Every Qt3DRender::Render::Attribute
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQt3DRender_Render_AttributeCall0)(const void *, const Qt3DCore::QNode *, bool, int *);
class CuteQt3DRender_Render_Attribute : public Qt3DRender::Render::Attribute {
public:
  using Qt3DRender::Render::Attribute::Attribute;
  void *taken[1] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN8Qt3DCore12QBackendNode16syncFromFrontEndEPKNS_5QNodeEb")) {
      taken[0] = call;
      return true;
    }
    return false;
  }

  //  void Qt3DRender::Render::Attribute::syncFromFrontEnd(const
  //      Qt3DCore::QNode *frontEnd, bool firstTime)
  void syncFromFrontEnd(
      const Qt3DCore::QNode *frontEnd,
      bool firstTime) override {
    if (taken[0]) {
      int handled = 0;
      CuteQt3DRender_Render_AttributeCall0 call = reinterpret_cast<CuteQt3DRender_Render_AttributeCall0>(taken[0]);
      call(this, frontEnd, firstTime, &handled);
      if (handled) return;
    }
    Qt3DRender::Render::Attribute::syncFromFrontEnd(frontEnd, firstTime);
  }
};

//  Qt3DRender::Render::Attribute::Attribute()
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::Attribute *ritual_ZN10Qt3DRender6Render9AttributeC1Ev() {
  return new CuteQt3DRender_Render_Attribute();
}

//  Qt3DRender::Render::Attribute::~Attribute()
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender6Render9AttributeD1Ev(
    Qt3DRender::Render::Attribute *self) {
  delete self;
}

//  void Qt3DRender::Render::Attribute::cleanup()
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender6Render9Attribute7cleanupEv(
    Qt3DRender::Render::Attribute *self) {
  self->cleanup();
}

//  void Qt3DRender::Render::Attribute::syncFromFrontEnd(const
//      Qt3DCore::QNode *frontEnd, bool firstTime)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender6Render9Attribute16syncFromFrontEndEPKN8Qt3DCore5QNodeEb(
    Qt3DRender::Render::Attribute *self,
    const Qt3DCore::QNode *frontEnd,
    bool firstTime) {
  self->syncFromFrontEnd(frontEnd, firstTime);
}

//  Qt3DCore::QNodeId Qt3DRender::Render::Attribute::bufferId() const
extern "C" Q_DECL_EXPORT
Qt3DCore::QNodeId *ritual_ZNK10Qt3DRender6Render9Attribute8bufferIdEv(
    const Qt3DRender::Render::Attribute *self) {
  return new Qt3DCore::QNodeId(self->bufferId());
}

//  QString Qt3DRender::Render::Attribute::name() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK10Qt3DRender6Render9Attribute4nameEv(
    const Qt3DRender::Render::Attribute *self) {
  return new QString(self->name());
}

//  int Qt3DRender::Render::Attribute::nameId() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK10Qt3DRender6Render9Attribute6nameIdEv(
    const Qt3DRender::Render::Attribute *self) {
  return self->nameId();
}

//  Qt3DCore::QAttribute::VertexBaseType
//      Qt3DRender::Render::Attribute::vertexBaseType() const
extern "C" Q_DECL_EXPORT
Qt3DCore::QAttribute::VertexBaseType ritual_ZNK10Qt3DRender6Render9Attribute14vertexBaseTypeEv(
    const Qt3DRender::Render::Attribute *self) {
  return self->vertexBaseType();
}

//  uint Qt3DRender::Render::Attribute::vertexSize() const
extern "C" Q_DECL_EXPORT
uint ritual_ZNK10Qt3DRender6Render9Attribute10vertexSizeEv(
    const Qt3DRender::Render::Attribute *self) {
  return self->vertexSize();
}

//  uint Qt3DRender::Render::Attribute::count() const
extern "C" Q_DECL_EXPORT
uint ritual_ZNK10Qt3DRender6Render9Attribute5countEv(
    const Qt3DRender::Render::Attribute *self) {
  return self->count();
}

//  uint Qt3DRender::Render::Attribute::byteStride() const
extern "C" Q_DECL_EXPORT
uint ritual_ZNK10Qt3DRender6Render9Attribute10byteStrideEv(
    const Qt3DRender::Render::Attribute *self) {
  return self->byteStride();
}

//  uint Qt3DRender::Render::Attribute::byteOffset() const
extern "C" Q_DECL_EXPORT
uint ritual_ZNK10Qt3DRender6Render9Attribute10byteOffsetEv(
    const Qt3DRender::Render::Attribute *self) {
  return self->byteOffset();
}

//  uint Qt3DRender::Render::Attribute::divisor() const
extern "C" Q_DECL_EXPORT
uint ritual_ZNK10Qt3DRender6Render9Attribute7divisorEv(
    const Qt3DRender::Render::Attribute *self) {
  return self->divisor();
}

//  Qt3DCore::QAttribute::AttributeType
//      Qt3DRender::Render::Attribute::attributeType() const
extern "C" Q_DECL_EXPORT
Qt3DCore::QAttribute::AttributeType ritual_ZNK10Qt3DRender6Render9Attribute13attributeTypeEv(
    const Qt3DRender::Render::Attribute *self) {
  return self->attributeType();
}

//  bool Qt3DRender::Render::Attribute::isDirty() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK10Qt3DRender6Render9Attribute7isDirtyEv(
    const Qt3DRender::Render::Attribute *self) {
  return self->isDirty();
}

//  void Qt3DRender::Render::Attribute::unsetDirty()
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender6Render9Attribute10unsetDirtyEv(
    Qt3DRender::Render::Attribute *self) {
  self->unsetDirty();
}

//  a Python function taken by a CuteQt3DRender_Render_Attribute, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_Qt3DRender_Render_Attribute(
    Qt3DRender::Render::Attribute *self,
    const char *key,
    void *call) {
  return static_cast<CuteQt3DRender_Render_Attribute *>(self)->take(key, call);
}

//  void Qt3DRender::Render::Attribute::syncFromFrontEnd(const
//      Qt3DCore::QNode *frontEnd, bool firstTime)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN10Qt3DRender6Render9Attribute16syncFromFrontEndEPKN8Qt3DCore5QNodeEb(
    Qt3DRender::Render::Attribute *self,
    const Qt3DCore::QNode *frontEnd,
    bool firstTime) {
  self->Qt3DRender::Render::Attribute::syncFromFrontEnd(frontEnd, firstTime);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member Qt3DCore::QNodeId
//      Qt3DRender::Render::Attribute::m_bufferId
extern "C" Q_DECL_EXPORT
Qt3DCore::QNodeId *ritual_get_10Qt3DRender6Render9Attribute10m_bufferId(
    Qt3DRender::Render::Attribute *self) {
  return &self->m_bufferId;
}

//  writes the data member Qt3DCore::QNodeId
//      Qt3DRender::Render::Attribute::m_bufferId
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render9Attribute10m_bufferId(
    Qt3DRender::Render::Attribute *self,
    const Qt3DCore::QNodeId *value) {
  self->m_bufferId = *value;
}

//  reads the data member QString Qt3DRender::Render::Attribute::m_name
extern "C" Q_DECL_EXPORT
QString *ritual_get_10Qt3DRender6Render9Attribute6m_name(
    Qt3DRender::Render::Attribute *self) {
  return new QString(self->m_name);
}

//  writes the data member QString Qt3DRender::Render::Attribute::m_name
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render9Attribute6m_name(
    Qt3DRender::Render::Attribute *self,
    const QString *value) {
  self->m_name = *value;
}

//  reads the data member int Qt3DRender::Render::Attribute::m_nameId
extern "C" Q_DECL_EXPORT
int ritual_get_10Qt3DRender6Render9Attribute8m_nameId(
    Qt3DRender::Render::Attribute *self) {
  return self->m_nameId;
}

//  writes the data member int Qt3DRender::Render::Attribute::m_nameId
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render9Attribute8m_nameId(
    Qt3DRender::Render::Attribute *self,
    int value) {
  self->m_nameId = value;
}

//  reads the data member Qt3DCore::QAttribute::VertexBaseType
//      Qt3DRender::Render::Attribute::m_vertexBaseType
extern "C" Q_DECL_EXPORT
Qt3DCore::QAttribute::VertexBaseType ritual_get_10Qt3DRender6Render9Attribute16m_vertexBaseType(
    Qt3DRender::Render::Attribute *self) {
  return self->m_vertexBaseType;
}

//  writes the data member Qt3DCore::QAttribute::VertexBaseType
//      Qt3DRender::Render::Attribute::m_vertexBaseType
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render9Attribute16m_vertexBaseType(
    Qt3DRender::Render::Attribute *self,
    Qt3DCore::QAttribute::VertexBaseType value) {
  self->m_vertexBaseType = value;
}

//  reads the data member uint Qt3DRender::Render::Attribute::m_vertexSize
extern "C" Q_DECL_EXPORT
uint ritual_get_10Qt3DRender6Render9Attribute12m_vertexSize(
    Qt3DRender::Render::Attribute *self) {
  return self->m_vertexSize;
}

//  writes the data member uint Qt3DRender::Render::Attribute::m_vertexSize
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render9Attribute12m_vertexSize(
    Qt3DRender::Render::Attribute *self,
    uint value) {
  self->m_vertexSize = value;
}

//  reads the data member uint Qt3DRender::Render::Attribute::m_count
extern "C" Q_DECL_EXPORT
uint ritual_get_10Qt3DRender6Render9Attribute7m_count(
    Qt3DRender::Render::Attribute *self) {
  return self->m_count;
}

//  writes the data member uint Qt3DRender::Render::Attribute::m_count
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render9Attribute7m_count(
    Qt3DRender::Render::Attribute *self,
    uint value) {
  self->m_count = value;
}

//  reads the data member uint Qt3DRender::Render::Attribute::m_byteStride
extern "C" Q_DECL_EXPORT
uint ritual_get_10Qt3DRender6Render9Attribute12m_byteStride(
    Qt3DRender::Render::Attribute *self) {
  return self->m_byteStride;
}

//  writes the data member uint Qt3DRender::Render::Attribute::m_byteStride
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render9Attribute12m_byteStride(
    Qt3DRender::Render::Attribute *self,
    uint value) {
  self->m_byteStride = value;
}

//  reads the data member uint Qt3DRender::Render::Attribute::m_byteOffset
extern "C" Q_DECL_EXPORT
uint ritual_get_10Qt3DRender6Render9Attribute12m_byteOffset(
    Qt3DRender::Render::Attribute *self) {
  return self->m_byteOffset;
}

//  writes the data member uint Qt3DRender::Render::Attribute::m_byteOffset
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render9Attribute12m_byteOffset(
    Qt3DRender::Render::Attribute *self,
    uint value) {
  self->m_byteOffset = value;
}

//  reads the data member uint Qt3DRender::Render::Attribute::m_divisor
extern "C" Q_DECL_EXPORT
uint ritual_get_10Qt3DRender6Render9Attribute9m_divisor(
    Qt3DRender::Render::Attribute *self) {
  return self->m_divisor;
}

//  writes the data member uint Qt3DRender::Render::Attribute::m_divisor
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render9Attribute9m_divisor(
    Qt3DRender::Render::Attribute *self,
    uint value) {
  self->m_divisor = value;
}

//  reads the data member Qt3DCore::QAttribute::AttributeType
//      Qt3DRender::Render::Attribute::m_attributeType
extern "C" Q_DECL_EXPORT
Qt3DCore::QAttribute::AttributeType ritual_get_10Qt3DRender6Render9Attribute15m_attributeType(
    Qt3DRender::Render::Attribute *self) {
  return self->m_attributeType;
}

//  writes the data member Qt3DCore::QAttribute::AttributeType
//      Qt3DRender::Render::Attribute::m_attributeType
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render9Attribute15m_attributeType(
    Qt3DRender::Render::Attribute *self,
    Qt3DCore::QAttribute::AttributeType value) {
  self->m_attributeType = value;
}

//  reads the data member bool
//      Qt3DRender::Render::Attribute::m_attributeDirty
extern "C" Q_DECL_EXPORT
bool ritual_get_10Qt3DRender6Render9Attribute16m_attributeDirty(
    Qt3DRender::Render::Attribute *self) {
  return self->m_attributeDirty;
}

//  writes the data member bool
//      Qt3DRender::Render::Attribute::m_attributeDirty
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render9Attribute16m_attributeDirty(
    Qt3DRender::Render::Attribute *self,
    bool value) {
  self->m_attributeDirty = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt3DRender::Render::Attribute, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DRender_Render_Attribute() {
  return new QMetaType(QMetaType::fromType<Qt3DRender::Render::Attribute>());
}
