//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/qoperatingsystemversion.h, Qt 6.12.0. Changes made here are lost.
//  Edited by hand on 2026-12-06, at the end of the file:
//  ritual_cute_os_version_is_any_of_type, for
//  QOperatingSystemVersionBase.isAnyOfType.
#include <QtCore/qoperatingsystemversion.h>
#include <QtCore/qstring.h>
#include <QtCore/qversionnumber.h>
#include <QtCore/QOperatingSystemVersionBase>

//  QOperatingSystemVersionBase::QOperatingSystemVersionBase(OSType osType,
//      int vmajor, int vminor, int vmicro)
extern "C" Q_DECL_EXPORT
QOperatingSystemVersionBase *ritual_ZN27QOperatingSystemVersionBaseC1ENS_6OSTypeEiii(
    QOperatingSystemVersionBase::OSType osType,
    int vmajor,
    int vminor,
    int vmicro) {
  return new QOperatingSystemVersionBase(osType, vmajor, vminor, vmicro);
}

//  QOperatingSystemVersionBase QOperatingSystemVersionBase::current()
extern "C" Q_DECL_EXPORT
QOperatingSystemVersionBase *ritual_ZN27QOperatingSystemVersionBase7currentEv() {
  return new QOperatingSystemVersionBase(
      QOperatingSystemVersionBase::current());
}

//  QString QOperatingSystemVersionBase::name(QOperatingSystemVersionBase
//      osversion)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN27QOperatingSystemVersionBase4nameES_(
    const QOperatingSystemVersionBase *osversion) {
  return new QString(QOperatingSystemVersionBase::name(*osversion));
}

//  bool
//      QOperatingSystemVersionBase::isAnyOfType(std::initializer_list<OSType
//      > types, OSType type)
extern "C" Q_DECL_EXPORT
bool ritual_ZN27QOperatingSystemVersionBase11isAnyOfTypeESt16initializer_listINS_6OSTypeEES1_(
    const std::initializer_list<QOperatingSystemVersionBase::OSType> *types,
    QOperatingSystemVersionBase::OSType type) {
  return QOperatingSystemVersionBase::isAnyOfType(*types, type);
}

//  OSType QOperatingSystemVersionBase::currentType()
extern "C" Q_DECL_EXPORT
QOperatingSystemVersionBase::OSType ritual_ZN27QOperatingSystemVersionBase11currentTypeEv() {
  return QOperatingSystemVersionBase::currentType();
}

//  QVersionNumber QOperatingSystemVersionBase::version() const
extern "C" Q_DECL_EXPORT
QVersionNumber *ritual_ZNK27QOperatingSystemVersionBase7versionEv(
    const QOperatingSystemVersionBase *self) {
  return new QVersionNumber(self->version());
}

//  int QOperatingSystemVersionBase::majorVersion() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK27QOperatingSystemVersionBase12majorVersionEv(
    const QOperatingSystemVersionBase *self) {
  return self->majorVersion();
}

//  int QOperatingSystemVersionBase::minorVersion() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK27QOperatingSystemVersionBase12minorVersionEv(
    const QOperatingSystemVersionBase *self) {
  return self->minorVersion();
}

//  int QOperatingSystemVersionBase::microVersion() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK27QOperatingSystemVersionBase12microVersionEv(
    const QOperatingSystemVersionBase *self) {
  return self->microVersion();
}

//  int QOperatingSystemVersionBase::segmentCount() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK27QOperatingSystemVersionBase12segmentCountEv(
    const QOperatingSystemVersionBase *self) {
  return self->segmentCount();
}

//  bool
//      QOperatingSystemVersionBase::isAnyOfType(std::initializer_list<OSType
//      > types) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK27QOperatingSystemVersionBase11isAnyOfTypeESt16initializer_listINS_6OSTypeEE(
    const QOperatingSystemVersionBase *self,
    const std::initializer_list<QOperatingSystemVersionBase::OSType> *types) {
  return self->isAnyOfType(*types);
}

//  OSType QOperatingSystemVersionBase::type() const
extern "C" Q_DECL_EXPORT
QOperatingSystemVersionBase::OSType ritual_ZNK27QOperatingSystemVersionBase4typeEv(
    const QOperatingSystemVersionBase *self) {
  return self->type();
}

//  QString QOperatingSystemVersionBase::name() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK27QOperatingSystemVersionBase4nameEv(
    const QOperatingSystemVersionBase *self) {
  return new QString(self->name());
}

//  int QOperatingSystemVersionBase::compare(QOperatingSystemVersionBase v1,
//      QOperatingSystemVersionBase v2)
extern "C" Q_DECL_EXPORT
int ritual_ZN27QOperatingSystemVersionBase7compareES_S_(
    const QOperatingSystemVersionBase *v1,
    const QOperatingSystemVersionBase *v2) {
  return QOperatingSystemVersionBase::compare(*v1, *v2);
}

#if !(defined(__cpp_lib_three_way_comparison))
//  bool operator>(QOperatingSystemVersionBase lhs,
//      QOperatingSystemVersionBase rhs)
extern "C" Q_DECL_EXPORT
bool ritual_Zgt27QOperatingSystemVersionBaseS_(
    const QOperatingSystemVersionBase *lhs,
    const QOperatingSystemVersionBase *rhs) {
  return operator>(*lhs, *rhs);
}
#endif  // !(defined(__cpp_lib_three_way_comparison))

#if !(defined(__cpp_lib_three_way_comparison))
//  bool operator>=(QOperatingSystemVersionBase lhs,
//      QOperatingSystemVersionBase rhs)
extern "C" Q_DECL_EXPORT
bool ritual_Zge27QOperatingSystemVersionBaseS_(
    const QOperatingSystemVersionBase *lhs,
    const QOperatingSystemVersionBase *rhs) {
  return operator>=(*lhs, *rhs);
}
#endif  // !(defined(__cpp_lib_three_way_comparison))

#if !(defined(__cpp_lib_three_way_comparison))
//  bool operator<(QOperatingSystemVersionBase lhs,
//      QOperatingSystemVersionBase rhs)
extern "C" Q_DECL_EXPORT
bool ritual_Zlt27QOperatingSystemVersionBaseS_(
    const QOperatingSystemVersionBase *lhs,
    const QOperatingSystemVersionBase *rhs) {
  return operator<(*lhs, *rhs);
}
#endif  // !(defined(__cpp_lib_three_way_comparison))

#if !(defined(__cpp_lib_three_way_comparison))
//  bool operator<=(QOperatingSystemVersionBase lhs,
//      QOperatingSystemVersionBase rhs)
extern "C" Q_DECL_EXPORT
bool ritual_Zle27QOperatingSystemVersionBaseS_(
    const QOperatingSystemVersionBase *lhs,
    const QOperatingSystemVersionBase *rhs) {
  return operator<=(*lhs, *rhs);
}
#endif  // !(defined(__cpp_lib_three_way_comparison))

//  QOperatingSystemVersionBase::QOperatingSystemVersionBase()
extern "C" Q_DECL_EXPORT
QOperatingSystemVersionBase *ritual_ZN27QOperatingSystemVersionBaseC1Ev() {
  return new QOperatingSystemVersionBase();
}

//  QOperatingSystemVersionBase::~QOperatingSystemVersionBase()
extern "C" Q_DECL_EXPORT
void ritual_ZN27QOperatingSystemVersionBaseD1Ev(
    QOperatingSystemVersionBase *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QOperatingSystemVersionBase::QOperatingSystemVersionBase(const
//      QOperatingSystemVersionBase &other)
extern "C" Q_DECL_EXPORT
QOperatingSystemVersionBase *ritual_ZN27QOperatingSystemVersionBaseC1ERKS_(
    const QOperatingSystemVersionBase *other) {
  return new QOperatingSystemVersionBase(*other);
}









//  Added by hand on 2026-12-06, for QOperatingSystemVersionBase.isAnyOfType:
//  calls Qt's 'bool QOperatingSystemVersionBase::isAnyOfType(
//  std::initializer_list<OSType> types, OSType type)' for the 'count'
//  numbers of OSType at 'types'. C++ makes a std::initializer_list only of
//  a list in braces written in the code, of a length fixed there, so no
//  ritual can hand Qt one of the length Python gives. Qt's function says
//  whether 'type' is among 'types' (std::find), which is whether it is
//  among any one of them: Qt is asked of a list of each one in turn, up
//  to the first that holds it, and of the empty list where there is none.
extern "C" Q_DECL_EXPORT
bool ritual_cute_os_version_is_any_of_type(
    const int *types,
    qsizetype count,
    int type) {
  using OSType = QOperatingSystemVersionBase::OSType;
  const OSType wanted = static_cast<OSType>(type);
  if (count <= 0)
    return QOperatingSystemVersionBase::isAnyOfType({}, wanted);
  for (qsizetype index = 0; index < count; ++index) {
    const OSType each = static_cast<OSType>(types[index]);
    if (QOperatingSystemVersionBase::isAnyOfType({each}, wanted))
      return true;
  }
  return false;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QOperatingSystemVersionBase, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QOperatingSystemVersionBase() {
  return new QMetaType(QMetaType::fromType<QOperatingSystemVersionBase>());
}
