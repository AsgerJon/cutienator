//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick/qquickitemgrabresult.h, Qt 6.12.0. Changes made here are lost.
#include <QtQuick/QtQuick>
#include <QtQuick/qquickitemgrabresult.h>
#include <QtCore/qstring.h>
#include <QtGui/qimage.h>
#include <QtCore/qurl.h>

//  Only a class built on QQuickItemGrabResult may call these functions of it.
//  This one is, and makes them free for the rituals to call.
struct OwnQQuickItemGrabResult : QQuickItemGrabResult {
  using QQuickItemGrabResult::event;
};

//  const QMetaObject *QQuickItemGrabResult::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK20QQuickItemGrabResult10metaObjectEv(
    const QQuickItemGrabResult *self) {
  return self->metaObject();
}

//  void *QQuickItemGrabResult::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN20QQuickItemGrabResult11qt_metacastEPKc(
    QQuickItemGrabResult *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QQuickItemGrabResult::qt_metacall(QMetaObject::Call a0, int a1, void
//      **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN20QQuickItemGrabResult11qt_metacallEN11QMetaObject4CallEiPPv(
    QQuickItemGrabResult *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QQuickItemGrabResult::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN20QQuickItemGrabResult2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QQuickItemGrabResult::tr(s, c, n));
}

//  QImage QQuickItemGrabResult::image() const
extern "C" Q_DECL_EXPORT
QImage *ritual_ZNK20QQuickItemGrabResult5imageEv(
    const QQuickItemGrabResult *self) {
  return new QImage(self->image());
}

//  QUrl QQuickItemGrabResult::url() const
extern "C" Q_DECL_EXPORT
QUrl *ritual_ZNK20QQuickItemGrabResult3urlEv(
    const QQuickItemGrabResult *self) {
  return new QUrl(self->url());
}

//  bool QQuickItemGrabResult::saveToFile(const QString &fileName) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK20QQuickItemGrabResult10saveToFileERK7QString(
    const QQuickItemGrabResult *self,
    const QString *fileName) {
  return self->saveToFile(*fileName);
}

//  bool QQuickItemGrabResult::saveToFile(const QUrl &fileName) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK20QQuickItemGrabResult10saveToFileERK4QUrl(
    const QQuickItemGrabResult *self,
    const QUrl *fileName) {
  return self->saveToFile(*fileName);
}

//  bool QQuickItemGrabResult::event(QEvent *a0)
extern "C" Q_DECL_EXPORT
bool ritual_ZN20QQuickItemGrabResult5eventEP6QEvent(
    QQuickItemGrabResult *self,
    QEvent *a0) {
  return self->event(a0);
}

//  void QQuickItemGrabResult::ready()
extern "C" Q_DECL_EXPORT
void ritual_ZN20QQuickItemGrabResult5readyEv(QQuickItemGrabResult *self) {
  self->ready();
}

//  bool QQuickItemGrabResult::event(QEvent *a0)
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN20QQuickItemGrabResult5eventEP6QEvent(
    QQuickItemGrabResult *self,
    QEvent *a0) {
  return static_cast<OwnQQuickItemGrabResult *>(self)->OwnQQuickItemGrabResult::event(
      a0);
}
