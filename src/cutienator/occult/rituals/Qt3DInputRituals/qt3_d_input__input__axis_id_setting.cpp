//  Written by hand on 2026-11-25 from
//  Qt3DInput/6.12.0/Qt3DInput/private/qabstractphysicaldevicebackendnode_p_p.h,
//  Qt 6.12.0, from Qt's source. Kept as it is when the generator runs
//  again.
//  'AxisIdSetting' is a struct of data members: no function, constructor
//  or virtual function of it can be called, so no ritual is written.
//  Its header does not stand alone: Q_DECLARE_PUBLIC in it names
//  'QAbstractPhysicalDeviceBackendNode', which only the header of that
//  class declares, so that header is included first.
//  Edited by hand on 2026-11-30 (the hand fix): the rituals the cute class
//  calls that this file lacked are added at its end, under the heading of
//  that day: written by dev_tooling.RitualGenerator, with its probe compiled
//  as the summon compiles the file, which its probe of every part at once
//  refused.
#include <Qt3DInput/private/qt3dinput_global_p.h>
#include <Qt3DInput/Qt3DInput>
#include <Qt3DInput/private/qabstractphysicaldevicebackendnode_p.h>
#include <Qt3DInput/private/qabstractphysicaldevicebackendnode_p_p.h>

//  Added by dev_tooling.RitualGenerator on 2026-11-30 (the hand fix
//  of the classes its probe refused): the rituals the cute class
//  calls that this file did not have yet.

#include <Qt3DCore/qnodeid.h>
#include <QtCore/qlist.h>

//  Qt3DInput::Input::AxisIdSetting::AxisIdSetting()
extern "C" Q_DECL_EXPORT
Qt3DInput::Input::AxisIdSetting *ritual_ZN9Qt3DInput5Input13AxisIdSettingC1Ev() {
  return new Qt3DInput::Input::AxisIdSetting();
}

//  Qt3DInput::Input::AxisIdSetting::AxisIdSetting(const
//      Qt3DInput::Input::AxisIdSetting &other)
extern "C" Q_DECL_EXPORT
Qt3DInput::Input::AxisIdSetting *ritual_ZN9Qt3DInput5Input13AxisIdSettingC1ERKS1_(
    const Qt3DInput::Input::AxisIdSetting *other) {
  return new Qt3DInput::Input::AxisIdSetting(*other);
}

//  Qt3DInput::Input::AxisIdSetting::~AxisIdSetting()
extern "C" Q_DECL_EXPORT
void ritual_ZN9Qt3DInput5Input13AxisIdSettingD1Ev(
    Qt3DInput::Input::AxisIdSetting *self) {
  delete self;
}

//  reads the data member int
//      Qt3DInput::Input::AxisIdSetting::m_axisIdentifier
extern "C" Q_DECL_EXPORT
int ritual_get_9Qt3DInput5Input13AxisIdSetting16m_axisIdentifier(
    Qt3DInput::Input::AxisIdSetting *self) {
  return self->m_axisIdentifier;
}

//  writes the data member int
//      Qt3DInput::Input::AxisIdSetting::m_axisIdentifier
extern "C" Q_DECL_EXPORT
void ritual_set_9Qt3DInput5Input13AxisIdSetting16m_axisIdentifier(
    Qt3DInput::Input::AxisIdSetting *self,
    int value) {
  self->m_axisIdentifier = value;
}

//  reads the data member Qt3DCore::QNodeId
//      Qt3DInput::Input::AxisIdSetting::m_axisSettingsId
extern "C" Q_DECL_EXPORT
Qt3DCore::QNodeId *ritual_get_9Qt3DInput5Input13AxisIdSetting16m_axisSettingsId(
    Qt3DInput::Input::AxisIdSetting *self) {
  return &self->m_axisSettingsId;
}

//  writes the data member Qt3DCore::QNodeId
//      Qt3DInput::Input::AxisIdSetting::m_axisSettingsId
extern "C" Q_DECL_EXPORT
void ritual_set_9Qt3DInput5Input13AxisIdSetting16m_axisSettingsId(
    Qt3DInput::Input::AxisIdSetting *self,
    const Qt3DCore::QNodeId *value) {
  self->m_axisSettingsId = *value;
}

//  QList<Qt3DInput::Input::AxisIdSetting>::QList()
extern "C" Q_DECL_EXPORT
QList<Qt3DInput::Input::AxisIdSetting> *ritual_list_make_Qt3DInput__Input__AxisIdSetting() {
  return new QList<Qt3DInput::Input::AxisIdSetting>();
}

//  void QList<Qt3DInput::Input::AxisIdSetting>::append(const
//      Qt3DInput::Input::AxisIdSetting &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_Qt3DInput__Input__AxisIdSetting(
    QList<Qt3DInput::Input::AxisIdSetting> *self,
    const Qt3DInput::Input::AxisIdSetting *element) {
  self->append(*element);
}

//  qsizetype QList<Qt3DInput::Input::AxisIdSetting>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_Qt3DInput__Input__AxisIdSetting(
    const QList<Qt3DInput::Input::AxisIdSetting> *self) {
  return self->size();
}

//  const Qt3DInput::Input::AxisIdSetting
//      &QList<Qt3DInput::Input::AxisIdSetting>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
Qt3DInput::Input::AxisIdSetting *ritual_list_at_Qt3DInput__Input__AxisIdSetting(
    const QList<Qt3DInput::Input::AxisIdSetting> *self,
    long long index) {
  return new Qt3DInput::Input::AxisIdSetting(self->at(index));
}

//  QList<Qt3DInput::Input::AxisIdSetting>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_Qt3DInput__Input__AxisIdSetting(
    QList<Qt3DInput::Input::AxisIdSetting> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt3DInput::Input::AxisIdSetting, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DInput_Input_AxisIdSetting() {
  return new QMetaType(QMetaType::fromType<Qt3DInput::Input::AxisIdSetting>());
}

//  the QMetaType of QList<Qt3DInput::Input::AxisIdSetting>, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_Qt3DInput__Input__AxisIdSetting() {
  return new QMetaType(QMetaType::fromType<QList<Qt3DInput::Input::AxisIdSetting>>());
}

//  the QMetaSequence of QList<Qt3DInput::Input::AxisIdSetting>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_Qt3DInput__Input__AxisIdSetting() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<Qt3DInput::Input::AxisIdSetting>>());
}
