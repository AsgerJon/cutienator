//  Written by dev_tooling.RitualGenerator from the records of
//  QtMultimedia/6.12.0/QtMultimedia/private/qaudiodevice_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtMultimedia/private/qtmultimediaglobal_p.h>
#include <QtMultimedia/QtMultimedia>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtMultimedia/private/qaudiodevice_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  bool QAudioDevicePrivateAllMembersEqual::operator()(const
//      QAudioDevicePrivate &lhs, const QAudioDevicePrivate &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZN34QAudioDevicePrivateAllMembersEqualclERK19QAudioDevicePrivateS2_(
    QAudioDevicePrivateAllMembersEqual *self,
    const QAudioDevicePrivate *lhs,
    const QAudioDevicePrivate *rhs) {
  return self->operator()(*lhs, *rhs);
}

//  QAudioDevicePrivateAllMembersEqual::~QAudioDevicePrivateAllMembersEqual()
extern "C" Q_DECL_EXPORT
void ritual_ZN34QAudioDevicePrivateAllMembersEqualD1Ev(
    QAudioDevicePrivateAllMembersEqual *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QAudioDevicePrivateAllMembersEqual::QAudioDevicePrivateAllMembersEqual()
extern "C" Q_DECL_EXPORT
QAudioDevicePrivateAllMembersEqual *ritual_ZN34QAudioDevicePrivateAllMembersEqualC1Ev() {
  return new QAudioDevicePrivateAllMembersEqual();
}

//  QAudioDevicePrivateAllMembersEqual::QAudioDevicePrivateAllMembersEqual(co
//      nst QAudioDevicePrivateAllMembersEqual &other)
extern "C" Q_DECL_EXPORT
QAudioDevicePrivateAllMembersEqual *ritual_ZN34QAudioDevicePrivateAllMembersEqualC1ERKS_(
    const QAudioDevicePrivateAllMembersEqual *other) {
  return new QAudioDevicePrivateAllMembersEqual(*other);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QAudioDevicePrivateAllMembersEqual, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QAudioDevicePrivateAllMembersEqual() {
  return new QMetaType(QMetaType::fromType<QAudioDevicePrivateAllMembersEqual>());
}
