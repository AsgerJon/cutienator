//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuickVectorImage/6.12.0/QtQuickVectorImage/private/qquickvectorimage_p.h,
//  Qt 6.12.0. Edited by hand on 2026-11-25: the ritual of 'qt_metacast'
//  is taken out, with its row, as no ritual file has one (the older file
//  of the package had none). The code compiles alone against Qt's Linux
//  kit; the test build's message was cut off inside 'qquickanimation_p.h'
//  (line 28), which this file cannot change. Kept as it is when the
//  generator runs again.
#include <QtCore/6.12.0/QtCore/private/qglobal_p.h>
#include <QtQuickVectorImage/QtQuickVectorImage>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuickVectorImage/6.12.0/QtQuickVectorImage/private/qquickvectorimage_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>

//  const QMetaObject *QQuickVectorImageAnimations::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK27QQuickVectorImageAnimations10metaObjectEv(
    const QQuickVectorImageAnimations *self) {
  return self->metaObject();
}

//  QString QQuickVectorImageAnimations::tr(const char *s, const char *c, int
//      n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN27QQuickVectorImageAnimations2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QQuickVectorImageAnimations::tr(s, c, n));
}

//  void QQuickVectorImageAnimations::qt_qmlMarker_anonymous()
extern "C" Q_DECL_EXPORT
void ritual_ZN27QQuickVectorImageAnimations22qt_qmlMarker_anonymousEv(
    QQuickVectorImageAnimations *self) {
  self->qt_qmlMarker_anonymous();
}

//  QQuickVectorImageAnimations::QQuickVectorImageAnimations(QObject *parent)
extern "C" Q_DECL_EXPORT
QQuickVectorImageAnimations *ritual_ZN27QQuickVectorImageAnimationsC1EP7QObject(
    QObject *parent) {
  return new QQuickVectorImageAnimations(parent);
}

//  int QQuickVectorImageAnimations::loops() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK27QQuickVectorImageAnimations5loopsEv(
    const QQuickVectorImageAnimations *self) {
  return self->loops();
}

//  void QQuickVectorImageAnimations::setLoops(int loops)
extern "C" Q_DECL_EXPORT
void ritual_ZN27QQuickVectorImageAnimations8setLoopsEi(
    QQuickVectorImageAnimations *self,
    int loops) {
  self->setLoops(loops);
}

//  bool QQuickVectorImageAnimations::paused() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK27QQuickVectorImageAnimations6pausedEv(
    const QQuickVectorImageAnimations *self) {
  return self->paused();
}

//  void QQuickVectorImageAnimations::setPaused(bool paused)
extern "C" Q_DECL_EXPORT
void ritual_ZN27QQuickVectorImageAnimations9setPausedEb(
    QQuickVectorImageAnimations *self,
    bool paused) {
  self->setPaused(paused);
}

//  void QQuickVectorImageAnimations::restart()
extern "C" Q_DECL_EXPORT
void ritual_ZN27QQuickVectorImageAnimations7restartEv(
    QQuickVectorImageAnimations *self) {
  self->restart();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member int QQuickVectorImageAnimations::m_loops
extern "C" Q_DECL_EXPORT
int ritual_get_27QQuickVectorImageAnimations7m_loops(
    QQuickVectorImageAnimations *self) {
  return self->m_loops;
}

//  writes the data member int QQuickVectorImageAnimations::m_loops
extern "C" Q_DECL_EXPORT
void ritual_set_27QQuickVectorImageAnimations7m_loops(
    QQuickVectorImageAnimations *self,
    int value) {
  self->m_loops = value;
}

//  reads the data member bool QQuickVectorImageAnimations::m_paused
extern "C" Q_DECL_EXPORT
bool ritual_get_27QQuickVectorImageAnimations8m_paused(
    QQuickVectorImageAnimations *self) {
  return self->m_paused;
}

//  writes the data member bool QQuickVectorImageAnimations::m_paused
extern "C" Q_DECL_EXPORT
void ritual_set_27QQuickVectorImageAnimations8m_paused(
    QQuickVectorImageAnimations *self,
    bool value) {
  self->m_paused = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-30: the rituals
//  the cute class calls that this file, edited by hand before the
//  generator of 2026-11-26, did not have yet.

//  void QQuickVectorImageAnimations::loopsChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN27QQuickVectorImageAnimations12loopsChangedEv(
    QQuickVectorImageAnimations *self) {
  self->loopsChanged();
}

//  void QQuickVectorImageAnimations::enabledChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN27QQuickVectorImageAnimations14enabledChangedEv(
    QQuickVectorImageAnimations *self) {
  self->enabledChanged();
}

//  void QQuickVectorImageAnimations::pausedChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN27QQuickVectorImageAnimations13pausedChangedEv(
    QQuickVectorImageAnimations *self) {
  self->pausedChanged();
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  void *QQuickVectorImageAnimations::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN27QQuickVectorImageAnimations11qt_metacastEPKc(
    QQuickVectorImageAnimations *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QQuickVectorImageAnimations::qt_metacall(QMetaObject::Call a0, int
//      a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN27QQuickVectorImageAnimations11qt_metacallEN11QMetaObject4CallEiPPv(
    QQuickVectorImageAnimations *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}
