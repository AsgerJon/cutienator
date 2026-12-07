//  Written by dev_tooling.RitualGenerator from the records of
//  QtOpenGL/qopenglversionprofile.h, Qt 6.12.0. Changes made here are lost.
//  Edited by hand on 2026-12-06: ritual_cute_version_profile_version.
#include <QtOpenGL/qopenglversionprofile.h>
#include <QtGui/qsurfaceformat.h>
#include <utility>

//  QOpenGLVersionProfile::QOpenGLVersionProfile()
extern "C" Q_DECL_EXPORT
QOpenGLVersionProfile *ritual_ZN21QOpenGLVersionProfileC1Ev() {
  return new QOpenGLVersionProfile();
}

//  QOpenGLVersionProfile::QOpenGLVersionProfile(const QSurfaceFormat
//      &format)
extern "C" Q_DECL_EXPORT
QOpenGLVersionProfile *ritual_ZN21QOpenGLVersionProfileC1ERK14QSurfaceFormat(
    const QSurfaceFormat *format) {
  return new QOpenGLVersionProfile(*format);
}

//  QOpenGLVersionProfile::QOpenGLVersionProfile(const QOpenGLVersionProfile
//      &other)
extern "C" Q_DECL_EXPORT
QOpenGLVersionProfile *ritual_ZN21QOpenGLVersionProfileC1ERKS_(
    const QOpenGLVersionProfile *other) {
  return new QOpenGLVersionProfile(*other);
}

//  QOpenGLVersionProfile::~QOpenGLVersionProfile()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QOpenGLVersionProfileD1Ev(QOpenGLVersionProfile *self) {
  delete self;
}

//  QOpenGLVersionProfile &QOpenGLVersionProfile::operator=(const
//      QOpenGLVersionProfile &rhs)
extern "C" Q_DECL_EXPORT
QOpenGLVersionProfile *ritual_ZN21QOpenGLVersionProfileaSERKS_(
    QOpenGLVersionProfile *self,
    const QOpenGLVersionProfile *rhs) {
  return &(self->operator=(*rhs));
}

//  std::pair<int, int> QOpenGLVersionProfile::version() const
extern "C" Q_DECL_EXPORT
std::pair<int, int> *ritual_ZNK21QOpenGLVersionProfile7versionEv(
    const QOpenGLVersionProfile *self) {
  return new std::pair<int, int>(self->version());
}

//  void QOpenGLVersionProfile::setVersion(int majorVersion, int
//      minorVersion)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QOpenGLVersionProfile10setVersionEii(
    QOpenGLVersionProfile *self,
    int majorVersion,
    int minorVersion) {
  self->setVersion(majorVersion, minorVersion);
}

//  QSurfaceFormat::OpenGLContextProfile QOpenGLVersionProfile::profile()
//      const
extern "C" Q_DECL_EXPORT
QSurfaceFormat::OpenGLContextProfile ritual_ZNK21QOpenGLVersionProfile7profileEv(
    const QOpenGLVersionProfile *self) {
  return self->profile();
}

//  void
//      QOpenGLVersionProfile::setProfile(QSurfaceFormat::OpenGLContextProfil
//      e profile)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QOpenGLVersionProfile10setProfileEN14QSurfaceFormat20OpenGLContextProfileE(
    QOpenGLVersionProfile *self,
    QSurfaceFormat::OpenGLContextProfile profile) {
  self->setProfile(profile);
}

//  bool QOpenGLVersionProfile::hasProfiles() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK21QOpenGLVersionProfile11hasProfilesEv(
    const QOpenGLVersionProfile *self) {
  return self->hasProfiles();
}

//  bool QOpenGLVersionProfile::isLegacyVersion() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK21QOpenGLVersionProfile15isLegacyVersionEv(
    const QOpenGLVersionProfile *self) {
  return self->isLegacyVersion();
}

//  bool QOpenGLVersionProfile::isValid() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK21QOpenGLVersionProfile7isValidEv(
    const QOpenGLVersionProfile *self) {
  return self->isValid();
}

//  bool operator==(const QOpenGLVersionProfile &lhs, const
//      QOpenGLVersionProfile &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZeqRK21QOpenGLVersionProfileS1_(
    const QOpenGLVersionProfile *lhs,
    const QOpenGLVersionProfile *rhs) {
  return operator==(*lhs, *rhs);
}

//  bool operator!=(const QOpenGLVersionProfile &lhs, const
//      QOpenGLVersionProfile &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZneRK21QOpenGLVersionProfileS1_(
    const QOpenGLVersionProfile *lhs,
    const QOpenGLVersionProfile *rhs) {
  return operator!=(*lhs, *rhs);
}

//  a std::pair<int, int> a ritual of QOpenGLVersionProfile gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QOpenGLVersionProfile__std_pair_int_int(
    std::pair<int, int> *self) {
  delete self;
}

//  std::pair<int, int> QOpenGLVersionProfile::version() const, written by
//  hand on 2026-12-06. The two members of the pair Qt gives are written to
//  the two places Python hands over, so no std::pair crosses to Python and
//  none is left for Python to remove.
extern "C" Q_DECL_EXPORT
void ritual_cute_version_profile_version(
    const QOpenGLVersionProfile *self,
    int *majorVersion,
    int *minorVersion) {
  const std::pair<int, int> version = self->version();
  *majorVersion = version.first;
  *minorVersion = version.second;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member QOpenGLVersionProfilePrivate *
//      QOpenGLVersionProfile::d
extern "C" Q_DECL_EXPORT
QOpenGLVersionProfilePrivate *ritual_get_21QOpenGLVersionProfile1d(
    QOpenGLVersionProfile *self) {
  return self->d;
}

//  writes the data member QOpenGLVersionProfilePrivate *
//      QOpenGLVersionProfile::d
extern "C" Q_DECL_EXPORT
void ritual_set_21QOpenGLVersionProfile1d(
    QOpenGLVersionProfile *self,
    QOpenGLVersionProfilePrivate *value) {
  self->d = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QOpenGLVersionProfile, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QOpenGLVersionProfile() {
  return new QMetaType(QMetaType::fromType<QOpenGLVersionProfile>());
}
