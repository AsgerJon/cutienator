//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/qoperatingsystemversion.h, Qt 6.12.0. Changes made here are lost.
//  Edited by hand on 2026-12-06, at the end of the file:
//  ritual_cute_os_version_is_any_of_type, for
//  QOperatingSystemVersionBase.isAnyOfType. Edited by hand on 2026-12-07,
//  at the end of the file: ritual_cute_os_version_current_impl, for
//  QOperatingSystemVersionBase.current_impl, with Qt's code of
//  'current_impl' for each system copied from Qt's source.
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

//  reads the data member OSType QOperatingSystemVersionBase::m_os
extern "C" Q_DECL_EXPORT
QOperatingSystemVersionBase::OSType ritual_get_27QOperatingSystemVersionBase4m_os(
    QOperatingSystemVersionBase *self) {
  return self->m_os;
}

//  writes the data member OSType QOperatingSystemVersionBase::m_os
extern "C" Q_DECL_EXPORT
void ritual_set_27QOperatingSystemVersionBase4m_os(
    QOperatingSystemVersionBase *self,
    QOperatingSystemVersionBase::OSType value) {
  self->m_os = value;
}

//  reads the data member int QOperatingSystemVersionBase::m_major
extern "C" Q_DECL_EXPORT
int ritual_get_27QOperatingSystemVersionBase7m_major(
    QOperatingSystemVersionBase *self) {
  return self->m_major;
}

//  writes the data member int QOperatingSystemVersionBase::m_major
extern "C" Q_DECL_EXPORT
void ritual_set_27QOperatingSystemVersionBase7m_major(
    QOperatingSystemVersionBase *self,
    int value) {
  self->m_major = value;
}

//  reads the data member int QOperatingSystemVersionBase::m_minor
extern "C" Q_DECL_EXPORT
int ritual_get_27QOperatingSystemVersionBase7m_minor(
    QOperatingSystemVersionBase *self) {
  return self->m_minor;
}

//  writes the data member int QOperatingSystemVersionBase::m_minor
extern "C" Q_DECL_EXPORT
void ritual_set_27QOperatingSystemVersionBase7m_minor(
    QOperatingSystemVersionBase *self,
    int value) {
  self->m_minor = value;
}

//  reads the data member int QOperatingSystemVersionBase::m_micro
extern "C" Q_DECL_EXPORT
int ritual_get_27QOperatingSystemVersionBase7m_micro(
    QOperatingSystemVersionBase *self) {
  return self->m_micro;
}

//  writes the data member int QOperatingSystemVersionBase::m_micro
extern "C" Q_DECL_EXPORT
void ritual_set_27QOperatingSystemVersionBase7m_micro(
    QOperatingSystemVersionBase *self,
    int value) {
  self->m_micro = value;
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

//  Added by hand on 2026-12-07, for
//  QOperatingSystemVersionBase.current_impl: Qt's library keeps
//  'QOperatingSystemVersionBase::current_impl()' to itself (a private
//  function no system's library offers), and it reads no data of the
//  library's own: it asks the system for its version afresh at each call,
//  where 'current()' keeps the first answer. So its code is copied here
//  from Qt's source, one copy for each system, as Qt's source has one, and
//  ritual_cute_os_version_current_impl calls it.
//    SPDX-License-Identifier: LicenseRef-Qt-Commercial OR
//      LGPL-3.0-only OR GPL-2.0-only OR GPL-3.0-only
#if defined(Q_OS_DARWIN)
#include <QtCore/private/qcore_mac_p.h>
#include <QtCore/qversionnumber.h>
#if QT_CONFIG(process)
#include <QtCore/qprocess.h>
#include <QtCore/qstringlist.h>
#endif
#include <objc/runtime.h>
#include <objc/message.h>

//  Foundation's 'NSOperatingSystemVersion', three NSInteger numbers, an
//  NSInteger being a 'long' on every Apple system Qt 6 runs on. Declared
//  here, as this file is C++ and Foundation's header Objective-C.
struct CuteOperatingSystemVersion {
  long majorVersion;
  long minorVersion;
  long patchVersion;
};

//  from src/corelib/global/qoperatingsystemversion_darwin.mm, line 20, as
//  _ZN27QOperatingSystemVersionBase12current_implEv
//  Copied by hand on 2026-12-07, with the word 'inline' put before it, and
//  with its one line of Objective-C,
//  'NSProcessInfo.processInfo.operatingSystemVersion', written as the
//  two calls of Objective-C's runtime it stands for. A structure of 24
//  bytes comes back through 'objc_msgSend_stret' on Intel Macs and through
//  'objc_msgSend' on Apple silicon, which has no '_stret'. The class
//  'objc_getClass' gives is passed as an 'id', which C++ takes whether
//  the system's header gives it as a 'Class' or an 'id'. '"..."_L1' is
//  written 'QLatin1StringView("...")', the same.
inline QOperatingSystemVersionBase
QOperatingSystemVersionBase::current_impl()
{
    QMacAutoReleasePool pool;

    id processInfo = reinterpret_cast<id (*)(id, SEL)>(objc_msgSend)(
        reinterpret_cast<id>(objc_getClass("NSProcessInfo")),
        sel_registerName("processInfo"));
    SEL versionSelector = sel_registerName("operatingSystemVersion");
#if defined(__x86_64__)
    CuteOperatingSystemVersion osv = reinterpret_cast<
        CuteOperatingSystemVersion (*)(id, SEL)>(objc_msgSend_stret)(
        processInfo, versionSelector);
#else
    CuteOperatingSystemVersion osv = reinterpret_cast<
        CuteOperatingSystemVersion (*)(id, SEL)>(objc_msgSend)(
        processInfo, versionSelector);
#endif
    QVersionNumber versionNumber(int(osv.majorVersion),
                                 int(osv.minorVersion),
                                 int(osv.patchVersion));

    if (versionNumber.majorVersion() == 10
        && versionNumber.minorVersion() >= 16) {
        // The process is running in system version compatibility mode,
        // due to the executable being built against a pre-macOS 11 SDK.
        // This might happen even if we require a more recent SDK for
        // building Qt applications, as the Qt 'app' might be a plugin
        // hosted inside a host that used an earlier SDK. But, since we
        // require a recent SDK for the Qt app itself, the application
        // should be prepared for versions numbers beyond 10, and we can
        // resolve the real version number here.
#if !defined(QT_BOOTSTRAPPED) && QT_CONFIG(process)
        QProcess sysctl;
        QProcessEnvironment nonCompatEnvironment;
        nonCompatEnvironment.insert(
            QLatin1StringView("SYSTEM_VERSION_COMPAT"),
            QLatin1StringView("0"));
        sysctl.setProcessEnvironment(nonCompatEnvironment);
        sysctl.start(QLatin1StringView("/usr/sbin/sysctl"),
                     QStringList() << QLatin1StringView("-b")
                     << QLatin1StringView("kern.osproductversion"));
        if (sysctl.waitForFinished()) {
            auto versionString = QString::fromLatin1(sysctl.readAll());
            auto nonCompatSystemVersion =
                QVersionNumber::fromString(versionString);
            if (!nonCompatSystemVersion.isNull())
                versionNumber = nonCompatSystemVersion;
        }
#endif
    }

    QOperatingSystemVersionBase operatingSystemVersion;
    operatingSystemVersion.m_os = currentType();
    operatingSystemVersion.m_major = versionNumber.majorVersion();
    operatingSystemVersion.m_minor = versionNumber.minorVersion();
    operatingSystemVersion.m_micro = versionNumber.microVersion();

    return operatingSystemVersion;
}
#define CUTIENATOR_HAS_CURRENT_IMPL
#elif defined(Q_OS_WIN)
#include <QtCore/qt_windows.h>

//  from src/corelib/global/qoperatingsystemversion_win.cpp, line 14
//  Copied by hand on 2026-12-07, with Windows' wide forms named where
//  Qt's file names the forms its build makes wide ('OSVERSIONINFOEXW' for
//  'OSVERSIONINFOEX', 'LPOSVERSIONINFOW' for 'LPOSVERSIONINFO'), as this
//  file may be compiled without 'UNICODE' and RtlGetVersion writes the
//  wide one, and with 'LONG' for 'NTSTATUS', which it is, as no header
//  this file includes names it. The address in Qt's comment below:
//  https://msdn.microsoft.com/en-us/library/windows/hardware/ff561910.aspx
static inline OSVERSIONINFOEXW determineWinOsVersion()
{
    OSVERSIONINFOEXW result = { sizeof(OSVERSIONINFOEXW), 0, 0, 0, 0,
                                {L'\0'}, 0, 0, 0, 0, 0};

    HMODULE ntdll = GetModuleHandleW(L"ntdll.dll");
    if (Q_UNLIKELY(!ntdll))
        return result;

    typedef LONG (NTAPI *RtlGetVersionFunction)(LPOSVERSIONINFOW);

    // RtlGetVersion is documented public API but we must load it
    // dynamically because linking to it at load time will not pass the
    // Windows App Certification Kit
    // (the address above)
    RtlGetVersionFunction pRtlGetVersion =
        reinterpret_cast<RtlGetVersionFunction>(
            reinterpret_cast<QFunctionPointer>(
                GetProcAddress(ntdll, "RtlGetVersion")));
    if (Q_UNLIKELY(!pRtlGetVersion))
        return result;

    // GetVersionEx() has been deprecated in Windows 8.1 and will return
    // only Windows 8 from that version on, so use the kernel API function.
    // always returns STATUS_SUCCESS
    pRtlGetVersion(reinterpret_cast<LPOSVERSIONINFOW>(&result));
    return result;
}

//  from src/corelib/global/qoperatingsystemversion_win.cpp, line 36
//  Copied by hand on 2026-12-07, as Qt's library of a release build has
//  it, which is the library cutienator is built on: Qt's lines under
//  'QT_DEBUG', which let the variable QT_WINVER_OVERRIDE stand in for the
//  system's version, are in a debug build of Qt's library only. 'static'
//  is put before it, as Qt's library does not offer it.
static OSVERSIONINFOEXW qWindowsVersionInfo()
{
    OSVERSIONINFOEXW realResult = determineWinOsVersion();
    return realResult;
}

//  from src/corelib/global/qoperatingsystemversion_win.cpp, line 81, as
//  _ZN27QOperatingSystemVersionBase12current_implEv
//  Copied by hand on 2026-12-07, with the word 'inline' put before it.
inline QOperatingSystemVersionBase
QOperatingSystemVersionBase::current_impl()
{
    QOperatingSystemVersionBase v;
    v.m_os = currentType();
    const OSVERSIONINFOEXW osv = qWindowsVersionInfo();
    v.m_major = osv.dwMajorVersion;
    v.m_minor = osv.dwMinorVersion;
    v.m_micro = osv.dwBuildNumber;
    return v;
}
#define CUTIENATOR_HAS_CURRENT_IMPL
#elif !defined(Q_OS_ANDROID) && !defined(Q_OS_HARMONY)

//  from src/corelib/global/qoperatingsystemversion.cpp, line 135, as
//  _ZN27QOperatingSystemVersionBase12current_implEv
//  Copied by hand on 2026-12-07, with the word 'inline' put before it, as
//  Qt's library has it on Linux: Qt's lines for Android and HarmonyOS,
//  which ask those systems, are left out with them.
inline QOperatingSystemVersionBase
QOperatingSystemVersionBase::current_impl()
{
    QOperatingSystemVersionBase version;
    version.m_os = currentType();
    version.m_major = -1;
    version.m_minor = -1;
    version.m_micro = -1;
    return version;
}
#define CUTIENATOR_HAS_CURRENT_IMPL
#endif

#ifdef CUTIENATOR_HAS_CURRENT_IMPL
//  QOperatingSystemVersionBase QOperatingSystemVersionBase::current_impl()
extern "C" Q_DECL_EXPORT
QOperatingSystemVersionBase *ritual_cute_os_version_current_impl() {
  return new QOperatingSystemVersionBase(
      QOperatingSystemVersionBase::current_impl());
}
#endif  // CUTIENATOR_HAS_CURRENT_IMPL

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
