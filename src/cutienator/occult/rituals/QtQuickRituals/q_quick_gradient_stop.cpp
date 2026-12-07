//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick/6.12.0/QtQuick/private/qquickrectangle_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtQuick/private/qtquickglobal_p.h>
#include <QtQuick/QtQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/private/qquickrectangle_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtGui/qcolor.h>

//  const QMetaObject *QQuickGradientStop::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK18QQuickGradientStop10metaObjectEv(
    const QQuickGradientStop *self) {
  return self->metaObject();
}

//  void *QQuickGradientStop::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN18QQuickGradientStop11qt_metacastEPKc(
    QQuickGradientStop *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QQuickGradientStop::qt_metacall(QMetaObject::Call a0, int a1, void
//      **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN18QQuickGradientStop11qt_metacallEN11QMetaObject4CallEiPPv(
    QQuickGradientStop *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QQuickGradientStop::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN18QQuickGradientStop2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QQuickGradientStop::tr(s, c, n));
}

//  QQuickGradientStop::QQuickGradientStop(QObject *parent)
extern "C" Q_DECL_EXPORT
QQuickGradientStop *ritual_ZN18QQuickGradientStopC1EP7QObject(
    QObject *parent) {
  return new QQuickGradientStop(parent);
}

//  qreal QQuickGradientStop::position() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK18QQuickGradientStop8positionEv(
    const QQuickGradientStop *self) {
  return self->position();
}

//  void QQuickGradientStop::setPosition(qreal position)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QQuickGradientStop11setPositionEd(
    QQuickGradientStop *self,
    qreal position) {
  self->setPosition(position);
}

//  QColor QQuickGradientStop::color() const
extern "C" Q_DECL_EXPORT
QColor *ritual_ZNK18QQuickGradientStop5colorEv(
    const QQuickGradientStop *self) {
  return new QColor(self->color());
}

//  void QQuickGradientStop::setColor(const QColor &color)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QQuickGradientStop8setColorERK6QColor(
    QQuickGradientStop *self,
    const QColor *color) {
  self->setColor(*color);
}

//  void QQuickGradientStop::updateGradient()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QQuickGradientStop14updateGradientEv(
    QQuickGradientStop *self) {
  self->updateGradient();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qlist.h>

//  reads the data member qreal QQuickGradientStop::m_position
extern "C" Q_DECL_EXPORT
qreal ritual_get_18QQuickGradientStop10m_position(QQuickGradientStop *self) {
  return self->m_position;
}

//  writes the data member qreal QQuickGradientStop::m_position
extern "C" Q_DECL_EXPORT
void ritual_set_18QQuickGradientStop10m_position(
    QQuickGradientStop *self,
    qreal value) {
  self->m_position = value;
}

//  reads the data member QColor QQuickGradientStop::m_color
extern "C" Q_DECL_EXPORT
QColor *ritual_get_18QQuickGradientStop7m_color(QQuickGradientStop *self) {
  return &self->m_color;
}

//  writes the data member QColor QQuickGradientStop::m_color
extern "C" Q_DECL_EXPORT
void ritual_set_18QQuickGradientStop7m_color(
    QQuickGradientStop *self,
    const QColor *value) {
  self->m_color = *value;
}

//  QList<QQuickGradientStop *>::QList()
extern "C" Q_DECL_EXPORT
QList<QQuickGradientStop *> *ritual_list_make_QQuickGradientStop_ptr() {
  return new QList<QQuickGradientStop *>();
}

//  void QList<QQuickGradientStop *>::append(const QQuickGradientStop *
//      &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QQuickGradientStop_ptr(
    QList<QQuickGradientStop *> *self,
    QQuickGradientStop *element) {
  self->append(element);
}

//  qsizetype QList<QQuickGradientStop *>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QQuickGradientStop_ptr(
    const QList<QQuickGradientStop *> *self) {
  return self->size();
}

//  const QQuickGradientStop * &QList<QQuickGradientStop *>::at(qsizetype i)
//      const
extern "C" Q_DECL_EXPORT
QQuickGradientStop *ritual_list_at_QQuickGradientStop_ptr(
    const QList<QQuickGradientStop *> *self,
    long long index) {
  return self->at(index);
}

//  QList<QQuickGradientStop *>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QQuickGradientStop_ptr(
    QList<QQuickGradientStop *> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QList<QQuickGradientStop *>, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QQuickGradientStop_ptr() {
  return new QMetaType(QMetaType::fromType<QList<QQuickGradientStop *>>());
}

//  the QMetaSequence of QList<QQuickGradientStop *>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QQuickGradientStop_ptr() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QQuickGradientStop *>>());
}
