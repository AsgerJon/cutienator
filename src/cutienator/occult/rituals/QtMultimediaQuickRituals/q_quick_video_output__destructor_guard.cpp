//  Written by dev_tooling.RitualGenerator from the records of
//  QtMultimediaQuick/6.12.0/QtMultimediaQuick/private/qquickvideooutput_p.h,
//  Qt 6.12.0. Changes made here are lost.
#include <QtMultimediaQuick/6.12.0/QtMultimediaQuick/private/qtmultimediaquickglobal_p.h>
#include <QtMultimediaQuick/QtMultimediaQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtMultimediaQuick/6.12.0/QtMultimediaQuick/private/qquickvideooutput_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QQuickVideoOutput::DestructorGuard::DestructorGuard()
extern "C" Q_DECL_EXPORT
QQuickVideoOutput::DestructorGuard *ritual_ZN17QQuickVideoOutput15DestructorGuardC1Ev() {
  return new QQuickVideoOutput::DestructorGuard();
}

//  reads the data member bool QQuickVideoOutput::DestructorGuard::m_isAlive
extern "C" Q_DECL_EXPORT
bool ritual_get_17QQuickVideoOutput15DestructorGuard9m_isAlive(
    QQuickVideoOutput::DestructorGuard *self) {
  return self->m_isAlive;
}

//  writes the data member bool QQuickVideoOutput::DestructorGuard::m_isAlive
extern "C" Q_DECL_EXPORT
void ritual_set_17QQuickVideoOutput15DestructorGuard9m_isAlive(
    QQuickVideoOutput::DestructorGuard *self,
    bool value) {
  self->m_isAlive = value;
}
