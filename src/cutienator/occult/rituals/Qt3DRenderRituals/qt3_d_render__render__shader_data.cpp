//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DRender/6.12.0/Qt3DRender/private/shaderdata_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <Qt3DRender/6.12.0/Qt3DRender/private/qt3drender_global_p.h>
#include <Qt3DRender/Qt3DRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DRender/6.12.0/Qt3DRender/private/shaderdata_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <cstring>

//  A Qt3DRender::Render::ShaderData that Python can take functions over in. Every Qt3DRender::Render::ShaderData
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQt3DRender_Render_ShaderDataCall0)(const void *, const Qt3DCore::QNode *, bool, int *);
class CuteQt3DRender_Render_ShaderData : public Qt3DRender::Render::ShaderData {
public:
  using Qt3DRender::Render::ShaderData::ShaderData;
  void *taken[1] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN8Qt3DCore12QBackendNode16syncFromFrontEndEPKNS_5QNodeEb")) {
      taken[0] = call;
      return true;
    }
    return false;
  }

  //  void Qt3DRender::Render::ShaderData::syncFromFrontEnd(const
  //      Qt3DCore::QNode *frontEnd, bool firstTime)
  void syncFromFrontEnd(
      const Qt3DCore::QNode *frontEnd,
      bool firstTime) override {
    if (taken[0]) {
      int handled = 0;
      CuteQt3DRender_Render_ShaderDataCall0 call = reinterpret_cast<CuteQt3DRender_Render_ShaderDataCall0>(taken[0]);
      call(this, frontEnd, firstTime, &handled);
      if (handled) return;
    }
    Qt3DRender::Render::ShaderData::syncFromFrontEnd(frontEnd, firstTime);
  }
};

//  const QHash<QString, PropertyValue>
//      &Qt3DRender::Render::ShaderData::properties() const
extern "C" Q_DECL_EXPORT
const QHash<QString, Qt3DRender::Render::ShaderData::PropertyValue> *ritual_ZNK10Qt3DRender6Render10ShaderData10propertiesEv(
    const Qt3DRender::Render::ShaderData *self) {
  return &(self->properties());
}

//  a Python function taken by a CuteQt3DRender_Render_ShaderData, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_Qt3DRender_Render_ShaderData(
    Qt3DRender::Render::ShaderData *self,
    const char *key,
    void *call) {
  return static_cast<CuteQt3DRender_Render_ShaderData *>(self)->take(key, call);
}

//  void Qt3DRender::Render::ShaderData::syncFromFrontEnd(const
//      Qt3DCore::QNode *frontEnd, bool firstTime)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN10Qt3DRender6Render10ShaderData16syncFromFrontEndEPKN8Qt3DCore5QNodeEb(
    Qt3DRender::Render::ShaderData *self,
    const Qt3DCore::QNode *frontEnd,
    bool firstTime) {
  self->Qt3DRender::Render::ShaderData::syncFromFrontEnd(
      frontEnd,
      firstTime);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtGui/qmatrix4x4.h>

//  reads the data member Matrix4x4
//      Qt3DRender::Render::ShaderData::m_worldMatrix
extern "C" Q_DECL_EXPORT
QMatrix4x4 *ritual_get_10Qt3DRender6Render10ShaderData13m_worldMatrix(
    Qt3DRender::Render::ShaderData *self) {
  return new QMatrix4x4([](const auto &member) -> QMatrix4x4 {
    if constexpr (std::is_same_v<
        std::decay_t<decltype(member)>, QMatrix4x4>) {
      return member;
    } else {
      return member.toQMatrix4x4();
    }
  }(self->m_worldMatrix));
}

//  writes the data member Matrix4x4
//      Qt3DRender::Render::ShaderData::m_worldMatrix
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render10ShaderData13m_worldMatrix(
    Qt3DRender::Render::ShaderData *self,
    const QMatrix4x4 *value) {
  self->m_worldMatrix = decltype(self->m_worldMatrix)(*value);
}

//  reads the data member NodeManagers *
//      Qt3DRender::Render::ShaderData::m_managers
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::NodeManagers *ritual_get_10Qt3DRender6Render10ShaderData10m_managers(
    Qt3DRender::Render::ShaderData *self) {
  return self->m_managers;
}

//  writes the data member NodeManagers *
//      Qt3DRender::Render::ShaderData::m_managers
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render10ShaderData10m_managers(
    Qt3DRender::Render::ShaderData *self,
    Qt3DRender::Render::NodeManagers *value) {
  self->m_managers = value;
}
