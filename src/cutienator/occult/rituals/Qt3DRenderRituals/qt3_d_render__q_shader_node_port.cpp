//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DRender/6.12.0/Qt3DRender/private/qshadernodeport_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <Qt3DRender/private/qt3drender_global_p.h>
#include <Qt3DRender/Qt3DRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DRender/private/qshadernodeport_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt3DRender::QShaderNodePort::QShaderNodePort()
extern "C" Q_DECL_EXPORT
Qt3DRender::QShaderNodePort *ritual_ZN10Qt3DRender15QShaderNodePortC1Ev() {
  return new Qt3DRender::QShaderNodePort();
}

//  Qt3DRender::QShaderNodePort::~QShaderNodePort()
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender15QShaderNodePortD1Ev(
    Qt3DRender::QShaderNodePort *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qstring.h>
#include <QtCore/qlist.h>

//  Qt3DRender::QShaderNodePort::QShaderNodePort(const
//      Qt3DRender::QShaderNodePort &other)
extern "C" Q_DECL_EXPORT
Qt3DRender::QShaderNodePort *ritual_ZN10Qt3DRender15QShaderNodePortC1ERKS0_(
    const Qt3DRender::QShaderNodePort *other) {
  return new Qt3DRender::QShaderNodePort(*other);
}

//  reads the data member QShaderNodePort::Direction
//      Qt3DRender::QShaderNodePort::direction
extern "C" Q_DECL_EXPORT
Qt3DRender::QShaderNodePort::Direction ritual_get_10Qt3DRender15QShaderNodePort9direction(
    Qt3DRender::QShaderNodePort *self) {
  return self->direction;
}

//  writes the data member QShaderNodePort::Direction
//      Qt3DRender::QShaderNodePort::direction
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender15QShaderNodePort9direction(
    Qt3DRender::QShaderNodePort *self,
    Qt3DRender::QShaderNodePort::Direction value) {
  self->direction = value;
}

//  reads the data member QString Qt3DRender::QShaderNodePort::name
extern "C" Q_DECL_EXPORT
QString *ritual_get_10Qt3DRender15QShaderNodePort4name(
    Qt3DRender::QShaderNodePort *self) {
  return new QString(self->name);
}

//  writes the data member QString Qt3DRender::QShaderNodePort::name
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender15QShaderNodePort4name(
    Qt3DRender::QShaderNodePort *self,
    const QString *value) {
  self->name = *value;
}

//  QList<Qt3DRender::QShaderNodePort>::QList()
extern "C" Q_DECL_EXPORT
QList<Qt3DRender::QShaderNodePort> *ritual_list_make_Qt3DRender__QShaderNodePort() {
  return new QList<Qt3DRender::QShaderNodePort>();
}

//  void QList<Qt3DRender::QShaderNodePort>::append(const
//      Qt3DRender::QShaderNodePort &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_Qt3DRender__QShaderNodePort(
    QList<Qt3DRender::QShaderNodePort> *self,
    const Qt3DRender::QShaderNodePort *element) {
  self->append(*element);
}

//  qsizetype QList<Qt3DRender::QShaderNodePort>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_Qt3DRender__QShaderNodePort(
    const QList<Qt3DRender::QShaderNodePort> *self) {
  return self->size();
}

//  const Qt3DRender::QShaderNodePort
//      &QList<Qt3DRender::QShaderNodePort>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
Qt3DRender::QShaderNodePort *ritual_list_at_Qt3DRender__QShaderNodePort(
    const QList<Qt3DRender::QShaderNodePort> *self,
    long long index) {
  return new Qt3DRender::QShaderNodePort(self->at(index));
}

//  QList<Qt3DRender::QShaderNodePort>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_Qt3DRender__QShaderNodePort(
    QList<Qt3DRender::QShaderNodePort> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt3DRender::QShaderNodePort, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DRender_QShaderNodePort() {
  return new QMetaType(QMetaType::fromType<Qt3DRender::QShaderNodePort>());
}

//  the QMetaType of QList<Qt3DRender::QShaderNodePort>, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_Qt3DRender__QShaderNodePort() {
  return new QMetaType(QMetaType::fromType<QList<Qt3DRender::QShaderNodePort>>());
}

//  the QMetaSequence of QList<Qt3DRender::QShaderNodePort>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_Qt3DRender__QShaderNodePort() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<Qt3DRender::QShaderNodePort>>());
}
